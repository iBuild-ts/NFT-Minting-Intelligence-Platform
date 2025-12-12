import React, { useState } from 'react';
import { Search, Filter, Download } from 'lucide-react';

function MintsList() {
  const [mints] = useState([
    {
      id: 1,
      name: 'Pixel Apes NFT',
      blockchain: 'Ethereum',
      date: '2025-12-15',
      price: '0.5 ETH',
      supply: '5,000',
      whitelist: true,
      hype: 78,
      status: 'Upcoming',
    },
    {
      id: 2,
      name: 'Solana Surfers',
      blockchain: 'Solana',
      date: '2025-12-19',
      price: '0.1 SOL',
      supply: '10,000',
      whitelist: false,
      hype: 85,
      status: 'Upcoming',
    },
    {
      id: 3,
      name: 'Polygon Punks',
      blockchain: 'Polygon',
      date: '2025-12-13',
      price: '25 USD',
      supply: '2,000',
      whitelist: true,
      hype: 62,
      status: 'Upcoming',
    },
  ]);

  const [filters, setFilters] = useState({
    blockchain: '',
    minHype: 0,
    whitelist: false,
  });

  const getStatusColor = (status) => {
    switch (status) {
      case 'Upcoming':
        return 'bg-blue-500 text-white';
      case 'Live':
        return 'bg-green-500 text-white';
      case 'Completed':
        return 'bg-gray-500 text-white';
      default:
        return 'bg-gray-500 text-white';
    }
  };

  const getHypeColor = (hype) => {
    if (hype >= 80) return 'text-green-400';
    if (hype >= 60) return 'text-yellow-400';
    return 'text-red-400';
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">NFT Mints</h1>
        <p className="text-slate-400">Browse and filter upcoming NFT minting events</p>
      </div>

      {/* Filters */}
      <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
        <div className="flex flex-col md:flex-row gap-4">
          <div className="flex-1">
            <label className="block text-sm font-medium text-slate-300 mb-2">Search</label>
            <div className="relative">
              <Search className="absolute left-3 top-3 text-slate-500" size={18} />
              <input
                type="text"
                placeholder="Search projects..."
                className="w-full pl-10 pr-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white placeholder-slate-400 focus:outline-none focus:border-blue-500"
              />
            </div>
          </div>

          <div className="flex-1">
            <label className="block text-sm font-medium text-slate-300 mb-2">Blockchain</label>
            <select className="w-full px-4 py-2 bg-slate-700 border border-slate-600 rounded-lg text-white focus:outline-none focus:border-blue-500">
              <option value="">All Blockchains</option>
              <option value="ethereum">Ethereum</option>
              <option value="solana">Solana</option>
              <option value="polygon">Polygon</option>
            </select>
          </div>

          <div className="flex-1">
            <label className="block text-sm font-medium text-slate-300 mb-2">Min Hype Score</label>
            <input
              type="range"
              min="0"
              max="100"
              className="w-full"
              onChange={(e) => setFilters({ ...filters, minHype: e.target.value })}
            />
          </div>

          <div className="flex items-end gap-2">
            <button className="flex items-center gap-2 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition">
              <Filter size={18} />
              Apply
            </button>
            <button className="flex items-center gap-2 px-4 py-2 bg-slate-700 hover:bg-slate-600 text-white rounded-lg transition">
              <Download size={18} />
              Export
            </button>
          </div>
        </div>
      </div>

      {/* Table */}
      <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="bg-slate-900 border-b border-slate-700">
                <th className="px-6 py-4 text-left text-sm font-semibold text-slate-300">Project</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-slate-300">Blockchain</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-slate-300">Mint Date</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-slate-300">Price</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-slate-300">Supply</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-slate-300">Hype</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-slate-300">Status</th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-slate-300">Action</th>
              </tr>
            </thead>
            <tbody>
              {mints.map((mint) => (
                <tr key={mint.id} className="border-b border-slate-700 hover:bg-slate-700 hover:bg-opacity-30 transition">
                  <td className="px-6 py-4">
                    <div>
                      <p className="font-medium text-white">{mint.name}</p>
                      {mint.whitelist && (
                        <span className="text-xs bg-yellow-500 text-black px-2 py-1 rounded mt-1 inline-block">WL</span>
                      )}
                    </div>
                  </td>
                  <td className="px-6 py-4 text-slate-300">{mint.blockchain}</td>
                  <td className="px-6 py-4 text-slate-300">{mint.date}</td>
                  <td className="px-6 py-4 text-slate-300">{mint.price}</td>
                  <td className="px-6 py-4 text-slate-300">{mint.supply}</td>
                  <td className={`px-6 py-4 font-bold ${getHypeColor(mint.hype)}`}>{mint.hype}%</td>
                  <td className="px-6 py-4">
                    <span className={`px-3 py-1 rounded-full text-xs font-medium ${getStatusColor(mint.status)}`}>
                      {mint.status}
                    </span>
                  </td>
                  <td className="px-6 py-4">
                    <button className="text-blue-400 hover:text-blue-300 text-sm font-medium">
                      Details
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

export default MintsList;
