import React from 'react';
import { Menu, Bell, User, LogOut } from 'lucide-react';

function Navbar({ onMenuToggle, user }) {
  return (
    <nav className="bg-gradient-to-r from-slate-800 to-slate-900 border-b border-slate-700 px-6 py-4 flex items-center justify-between">
      <div className="flex items-center gap-4">
        <button
          onClick={onMenuToggle}
          className="p-2 hover:bg-slate-700 rounded-lg transition"
        >
          <Menu size={24} className="text-slate-300" />
        </button>
        
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 bg-gradient-to-br from-blue-500 to-purple-600 rounded-lg flex items-center justify-center">
            <span className="text-white font-bold text-sm">NFT</span>
          </div>
          <h1 className="text-xl font-bold text-white hidden sm:block">
            NFT Intelligence
          </h1>
        </div>
      </div>

      <div className="flex items-center gap-6">
        <button className="relative p-2 hover:bg-slate-700 rounded-lg transition">
          <Bell size={20} className="text-slate-300" />
          <span className="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full"></span>
        </button>

        <div className="flex items-center gap-3 pl-6 border-l border-slate-700">
          <div className="text-right hidden sm:block">
            <p className="text-sm font-medium text-white">{user?.username}</p>
            <p className="text-xs text-slate-400">{user?.email}</p>
          </div>
          
          <div className="w-10 h-10 bg-gradient-to-br from-blue-500 to-purple-600 rounded-full flex items-center justify-center">
            <User size={20} className="text-white" />
          </div>

          <button className="p-2 hover:bg-slate-700 rounded-lg transition">
            <LogOut size={20} className="text-slate-300" />
          </button>
        </div>
      </div>
    </nav>
  );
}

export default Navbar;
