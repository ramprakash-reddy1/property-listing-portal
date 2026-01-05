'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/contexts/AuthContext';
import Link from 'next/link';
import { Building2, Home, FileText, MessageSquare, Users, LogOut } from 'lucide-react';

export default function AdminLayout({
    children,
}: {
    children: React.ReactNode;
}) {
    const { user, loading, logout, isStaffOrAdmin } = useAuth();
    const router = useRouter();

    useEffect(() => {
        if (!loading && (!user || !isStaffOrAdmin)) {
            router.push('/auth/login');
        }
    }, [user, loading, isStaffOrAdmin, router]);

    if (loading) {
        return (
            <div className="min-h-screen flex items-center justify-center">
                <div className="text-center">
                    <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
                    <p className="mt-4 text-gray-600">Loading...</p>
                </div>
            </div>
        );
    }

    if (!user || !isStaffOrAdmin) {
        return null;
    }

    return (
        <div className="min-h-screen bg-gray-100">
            {/* Sidebar */}
            <aside className="fixed inset-y-0 left-0 w-64 bg-gray-900 text-white">
                <div className="flex items-center space-x-2 p-6 border-b border-gray-800">
                    <Building2 className="h-8 w-8 text-primary-400" />
                    <span className="text-xl font-bold">PropertyHub</span>
                </div>

                <nav className="p-4 space-y-2">
                    <Link
                        href="/admin"
                        className="flex items-center space-x-3 px-4 py-3 rounded-lg hover:bg-gray-800 transition"
                    >
                        <Home className="h-5 w-5" />
                        <span>Dashboard</span>
                    </Link>

                    <Link
                        href="/admin/properties"
                        className="flex items-center space-x-3 px-4 py-3 rounded-lg hover:bg-gray-800 transition"
                    >
                        <Building2 className="h-5 w-5" />
                        <span>Properties</span>
                    </Link>

                    <Link
                        href="/admin/inquiries"
                        className="flex items-center space-x-3 px-4 py-3 rounded-lg hover:bg-gray-800 transition"
                    >
                        <MessageSquare className="h-5 w-5" />
                        <span>Inquiries</span>
                    </Link>

                    <Link
                        href="/admin/portfolio"
                        className="flex items-center space-x-3 px-4 py-3 rounded-lg hover:bg-gray-800 transition"
                    >
                        <FileText className="h-5 w-5" />
                        <span>Portfolio</span>
                    </Link>

                    {user.role === 'admin' && (
                        <Link
                            href="/admin/users"
                            className="flex items-center space-x-3 px-4 py-3 rounded-lg hover:bg-gray-800 transition"
                        >
                            <Users className="h-5 w-5" />
                            <span>Users</span>
                        </Link>
                    )}
                </nav>

                <div className="absolute bottom-0 left-0 right-0 p-4 border-t border-gray-800">
                    <div className="flex items-center justify-between">
                        <div>
                            <p className="text-sm font-medium">{user.full_name}</p>
                            <p className="text-xs text-gray-400 capitalize">{user.role}</p>
                        </div>
                        <button
                            onClick={logout}
                            className="p-2 hover:bg-gray-800 rounded-lg transition"
                            title="Logout"
                        >
                            <LogOut className="h-5 w-5" />
                        </button>
                    </div>
                </div>
            </aside>

            {/* Main Content */}
            <div className="ml-64">
                {/* Top Bar */}
                <header className="bg-white shadow-sm">
                    <div className="px-8 py-4">
                        <div className="flex items-center justify-between">
                            <h1 className="text-2xl font-bold text-gray-900">Admin Dashboard</h1>
                            <Link
                                href="/"
                                className="text-sm text-gray-600 hover:text-gray-900 transition"
                            >
                                View Site →
                            </Link>
                        </div>
                    </div>
                </header>

                {/* Page Content */}
                <main className="p-8">
                    {children}
                </main>
            </div>
        </div>
    );
}
