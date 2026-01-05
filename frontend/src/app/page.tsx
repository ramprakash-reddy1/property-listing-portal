import Link from 'next/link';
import { Home, Building2, Briefcase, Phone } from 'lucide-react';

export default function HomePage() {
    return (
        <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-50">
            {/* Header */}
            <header className="bg-white shadow-sm">
                <nav className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
                    <div className="flex justify-between items-center">
                        <div className="flex items-center space-x-2">
                            <Building2 className="h-8 w-8 text-primary-600" />
                            <span className="text-2xl font-bold text-gray-900">PropertyHub</span>
                        </div>
                        <div className="hidden md:flex space-x-8">
                            <Link href="/properties" className="text-gray-700 hover:text-primary-600 transition">
                                Properties
                            </Link>
                            <Link href="/portfolio" className="text-gray-700 hover:text-primary-600 transition">
                                Portfolio
                            </Link>
                            <Link href="/about" className="text-gray-700 hover:text-primary-600 transition">
                                About
                            </Link>
                            <Link href="/contact" className="text-gray-700 hover:text-primary-600 transition">
                                Contact
                            </Link>
                        </div>
                        <div className="flex space-x-4">
                            <Link
                                href="/auth/login"
                                className="px-4 py-2 text-primary-600 hover:text-primary-700 transition"
                            >
                                Login
                            </Link>
                            <Link
                                href="/properties"
                                className="px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition"
                            >
                                Browse Properties
                            </Link>
                        </div>
                    </div>
                </nav>
            </header>

            {/* Hero Section */}
            <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
                <div className="text-center">
                    <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6">
                        Find Your Dream Property
                    </h1>
                    <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
                        Discover the perfect home, commercial space, or investment opportunity.
                        Your journey to the ideal property starts here.
                    </p>
                    <div className="flex justify-center space-x-4">
                        <Link
                            href="/properties"
                            className="px-8 py-4 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition text-lg font-semibold shadow-lg hover:shadow-xl"
                        >
                            Explore Properties
                        </Link>
                        <Link
                            href="/portfolio"
                            className="px-8 py-4 bg-white text-primary-600 border-2 border-primary-600 rounded-lg hover:bg-primary-50 transition text-lg font-semibold"
                        >
                            View Our Work
                        </Link>
                    </div>
                </div>
            </section>

            {/* Features Section */}
            <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
                <div className="grid md:grid-cols-3 gap-8">
                    <div className="bg-white p-8 rounded-xl shadow-md hover:shadow-lg transition">
                        <div className="bg-primary-100 w-12 h-12 rounded-lg flex items-center justify-center mb-4">
                            <Home className="h-6 w-6 text-primary-600" />
                        </div>
                        <h3 className="text-xl font-bold text-gray-900 mb-2">Buy & Sell</h3>
                        <p className="text-gray-600">
                            Browse our extensive collection of properties for sale. Find houses, flats, plots, and commercial spaces.
                        </p>
                    </div>

                    <div className="bg-white p-8 rounded-xl shadow-md hover:shadow-lg transition">
                        <div className="bg-primary-100 w-12 h-12 rounded-lg flex items-center justify-center mb-4">
                            <Building2 className="h-6 w-6 text-primary-600" />
                        </div>
                        <h3 className="text-xl font-bold text-gray-900 mb-2">Rentals</h3>
                        <p className="text-gray-600">
                            Looking to rent? Explore our rental properties with flexible terms and competitive pricing.
                        </p>
                    </div>

                    <div className="bg-white p-8 rounded-xl shadow-md hover:shadow-lg transition">
                        <div className="bg-primary-100 w-12 h-12 rounded-lg flex items-center justify-center mb-4">
                            <Briefcase className="h-6 w-6 text-primary-600" />
                        </div>
                        <h3 className="text-xl font-bold text-gray-900 mb-2">Construction</h3>
                        <p className="text-gray-600">
                            Expert construction and interior design services. View our portfolio of completed projects.
                        </p>
                    </div>
                </div>
            </section>

            {/* CTA Section */}
            <section className="bg-primary-600 text-white py-16">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
                    <h2 className="text-3xl md:text-4xl font-bold mb-4">
                        Ready to Get Started?
                    </h2>
                    <p className="text-xl mb-8 text-primary-100">
                        Contact us today to discuss your property needs
                    </p>
                    <Link
                        href="/contact"
                        className="inline-flex items-center px-8 py-4 bg-white text-primary-600 rounded-lg hover:bg-gray-100 transition text-lg font-semibold"
                    >
                        <Phone className="h-5 w-5 mr-2" />
                        Contact Us
                    </Link>
                </div>
            </section>

            {/* Footer */}
            <footer className="bg-gray-900 text-gray-300 py-12">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div className="grid md:grid-cols-4 gap-8">
                        <div>
                            <div className="flex items-center space-x-2 mb-4">
                                <Building2 className="h-6 w-6 text-primary-400" />
                                <span className="text-xl font-bold text-white">PropertyHub</span>
                            </div>
                            <p className="text-sm">
                                Your trusted partner in real estate. Find, buy, sell, and rent properties with ease.
                            </p>
                        </div>
                        <div>
                            <h4 className="text-white font-semibold mb-4">Quick Links</h4>
                            <ul className="space-y-2 text-sm">
                                <li><Link href="/properties" className="hover:text-white transition">Properties</Link></li>
                                <li><Link href="/portfolio" className="hover:text-white transition">Portfolio</Link></li>
                                <li><Link href="/about" className="hover:text-white transition">About Us</Link></li>
                                <li><Link href="/contact" className="hover:text-white transition">Contact</Link></li>
                            </ul>
                        </div>
                        <div>
                            <h4 className="text-white font-semibold mb-4">Property Types</h4>
                            <ul className="space-y-2 text-sm">
                                <li><Link href="/properties?type=house" className="hover:text-white transition">Houses</Link></li>
                                <li><Link href="/properties?type=flat" className="hover:text-white transition">Flats</Link></li>
                                <li><Link href="/properties?type=plot" className="hover:text-white transition">Plots</Link></li>
                                <li><Link href="/properties?type=commercial" className="hover:text-white transition">Commercial</Link></li>
                            </ul>
                        </div>
                        <div>
                            <h4 className="text-white font-semibold mb-4">Contact Info</h4>
                            <ul className="space-y-2 text-sm">
                                <li>Email: info@propertyhub.com</li>
                                <li>Phone: +1 (555) 123-4567</li>
                                <li>Address: 123 Main St, City</li>
                            </ul>
                        </div>
                    </div>
                    <div className="border-t border-gray-800 mt-8 pt-8 text-sm text-center">
                        <p>&copy; 2024 PropertyHub. All rights reserved.</p>
                    </div>
                </div>
            </footer>
        </div>
    );
}
