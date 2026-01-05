'use client';

import { Building2, MessageSquare, FileText, TrendingUp } from 'lucide-react';

export default function AdminDashboard() {
    return (
        <div className="space-y-8">
            <div>
                <h2 className="text-3xl font-bold text-gray-900 mb-2">Welcome Back!</h2>
                <p className="text-gray-600">Here's an overview of your property portal</p>
            </div>

            {/* Stats Grid */}
            <div className="grid md:grid-cols-4 gap-6">
                <div className="bg-white rounded-xl shadow-md p-6">
                    <div className="flex items-center justify-between mb-4">
                        <div className="bg-blue-100 p-3 rounded-lg">
                            <Building2 className="h-6 w-6 text-blue-600" />
                        </div>
                        <span className="text-sm text-green-600 font-medium">+12%</span>
                    </div>
                    <h3 className="text-2xl font-bold text-gray-900 mb-1">0</h3>
                    <p className="text-sm text-gray-600">Total Properties</p>
                </div>

                <div className="bg-white rounded-xl shadow-md p-6">
                    <div className="flex items-center justify-between mb-4">
                        <div className="bg-green-100 p-3 rounded-lg">
                            <TrendingUp className="h-6 w-6 text-green-600" />
                        </div>
                        <span className="text-sm text-green-600 font-medium">+8%</span>
                    </div>
                    <h3 className="text-2xl font-bold text-gray-900 mb-1">0</h3>
                    <p className="text-sm text-gray-600">Available</p>
                </div>

                <div className="bg-white rounded-xl shadow-md p-6">
                    <div className="flex items-center justify-between mb-4">
                        <div className="bg-purple-100 p-3 rounded-lg">
                            <MessageSquare className="h-6 w-6 text-purple-600" />
                        </div>
                        <span className="text-sm text-red-600 font-medium">+23%</span>
                    </div>
                    <h3 className="text-2xl font-bold text-gray-900 mb-1">0</h3>
                    <p className="text-sm text-gray-600">New Inquiries</p>
                </div>

                <div className="bg-white rounded-xl shadow-md p-6">
                    <div className="flex items-center justify-between mb-4">
                        <div className="bg-orange-100 p-3 rounded-lg">
                            <FileText className="h-6 w-6 text-orange-600" />
                        </div>
                        <span className="text-sm text-green-600 font-medium">+5%</span>
                    </div>
                    <h3 className="text-2xl font-bold text-gray-900 mb-1">0</h3>
                    <p className="text-sm text-gray-600">Portfolio Projects</p>
                </div>
            </div>

            {/* Quick Actions */}
            <div className="bg-white rounded-xl shadow-md p-6">
                <h3 className="text-lg font-bold text-gray-900 mb-4">Quick Actions</h3>
                <div className="grid md:grid-cols-3 gap-4">
                    <a
                        href="/admin/properties"
                        className="p-4 border-2 border-gray-200 rounded-lg hover:border-primary-500 hover:bg-primary-50 transition text-center"
                    >
                        <Building2 className="h-8 w-8 text-primary-600 mx-auto mb-2" />
                        <p className="font-medium text-gray-900">Add Property</p>
                    </a>

                    <a
                        href="/admin/inquiries"
                        className="p-4 border-2 border-gray-200 rounded-lg hover:border-primary-500 hover:bg-primary-50 transition text-center"
                    >
                        <MessageSquare className="h-8 w-8 text-primary-600 mx-auto mb-2" />
                        <p className="font-medium text-gray-900">View Inquiries</p>
                    </a>

                    <a
                        href="/admin/portfolio"
                        className="p-4 border-2 border-gray-200 rounded-lg hover:border-primary-500 hover:bg-primary-50 transition text-center"
                    >
                        <FileText className="h-8 w-8 text-primary-600 mx-auto mb-2" />
                        <p className="font-medium text-gray-900">Add Project</p>
                    </a>
                </div>
            </div>

            {/* Recent Activity */}
            <div className="bg-white rounded-xl shadow-md p-6">
                <h3 className="text-lg font-bold text-gray-900 mb-4">Recent Activity</h3>
                <div className="text-center py-8 text-gray-500">
                    <p>No recent activity to display</p>
                    <p className="text-sm mt-2">Start by adding properties or managing inquiries</p>
                </div>
            </div>
        </div>
    );
}
