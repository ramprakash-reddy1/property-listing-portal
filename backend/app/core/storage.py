import boto3
from botocore.exceptions import ClientError
from fastapi import UploadFile, HTTPException
from typing import Optional
import uuid
from pathlib import Path
from app.config import settings


class StorageService:
    """Service for handling file uploads to S3-compatible storage."""
    
    ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.webp'}
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    
    def __init__(self):
        """Initialize S3 client."""
        self.s3_client = boto3.client(
            's3',
            aws_access_key_id=settings.S3_ACCESS_KEY,
            aws_secret_access_key=settings.S3_SECRET_KEY,
            endpoint_url=settings.S3_ENDPOINT,
            region_name=settings.S3_REGION
        )
        self.bucket = settings.S3_BUCKET
    
    def validate_image(self, file: UploadFile) -> None:
        """
        Validate image file.
        
        Args:
            file: Uploaded file
            
        Raises:
            HTTPException: If file is invalid
        """
        # Check file extension
        file_ext = Path(file.filename).suffix.lower()
        if file_ext not in self.ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file type. Allowed: {', '.join(self.ALLOWED_EXTENSIONS)}"
            )
        
        # Check MIME type
        if not file.content_type.startswith('image/'):
            raise HTTPException(
                status_code=400,
                detail="File must be an image"
            )
    
    def upload_file(self, file: UploadFile, folder: str = "uploads") -> str:
        """
        Upload file to S3 and return public URL.
        
        Args:
            file: File to upload
            folder: Folder path in S3 bucket
            
        Returns:
            Public URL of uploaded file
            
        Raises:
            HTTPException: If upload fails
        """
        # Validate file
        self.validate_image(file)
        
        # Generate unique filename
        file_ext = Path(file.filename).suffix.lower()
        unique_filename = f"{uuid.uuid4()}{file_ext}"
        s3_key = f"{folder}/{unique_filename}"
        
        try:
            # Upload to S3
            self.s3_client.upload_fileobj(
                file.file,
                self.bucket,
                s3_key,
                ExtraArgs={
                    'ContentType': file.content_type,
                    'ACL': 'public-read'  # Make file publicly accessible
                }
            )
            
            # Construct public URL
            if 'amazonaws.com' in settings.S3_ENDPOINT:
                url = f"https://{self.bucket}.s3.{settings.S3_REGION}.amazonaws.com/{s3_key}"
            else:
                # For DigitalOcean Spaces or other S3-compatible services
                url = f"{settings.S3_ENDPOINT}/{self.bucket}/{s3_key}"
            
            return url
            
        except ClientError as e:
            raise HTTPException(
                status_code=500,
                detail=f"Failed to upload file: {str(e)}"
            )
    
    def delete_file(self, file_url: str) -> bool:
        """
        Delete file from S3.
        
        Args:
            file_url: Full URL of the file to delete
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Extract S3 key from URL
            # Handle both AWS and DigitalOcean Spaces URLs
            if self.bucket in file_url:
                s3_key = file_url.split(f"{self.bucket}/")[-1]
            else:
                return False
            
            self.s3_client.delete_object(Bucket=self.bucket, Key=s3_key)
            return True
            
        except ClientError:
            return False


# Global storage service instance
storage_service = StorageService()
