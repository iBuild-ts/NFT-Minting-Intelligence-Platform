import React from 'react';
import { BarChart3, TrendingUp, PieChart } from 'lucide-react';

function Analytics() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Analytics</h1>
        <p className="text-slate-400">Insights and trends from NFT minting data</p>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-slate-400 text-sm mb-2">Success Rate</p>
              <h3 className="text-3xl font-bold text-white">78.5%</h3>
            </div>
            <TrendingUp className="text-green-400" size={32} />
          </div>
        </div>

        <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-slate-400 text-sm mb-2">Avg Floor Price</p>
              <h3 className="text-3xl font-bold text-white">2.45 ETH</h3>
            </div>
            <BarChart3 className="text-blue-400" size={32} />
          </div>
        </div>

        <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-slate-400 text-sm mb-2">Total Volume</p>
              <h3 className="text-3xl font-bold text-white">$2.3M</h3>
            </div>
            <PieChart className="text-purple-400" size={32} />
          </div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
          <h3 className="text-lg font-bold text-white mb-4">Mints by Blockchain</h3>
          <div className="space-y-4">
            {[
              { name: 'Ethereum', value: 45, color: 'bg-blue-500' },
              { name: 'Solana', value: 35, color: 'bg-purple-500' },
              { name: 'Polygon', value: 20, color: 'bg-pink-500' },
            ].map((item) => (
              <div key={item.name}>
                <div className="flex justify-between mb-2">
                  <span className="text-sm text-slate-300">{item.name}</span>
                  <span className="text-sm font-bold text-white">{item.value}%</span>
                </div>
                <div className="w-full bg-slate-700 rounded-full h-2">
                  <div className={`${item.color} h-2 rounded-full`} style={{ width: `${item.value}%` }}></div>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
          <h3 className="text-lg font-bold text-white mb-4">Hype Score Distribution</h3>
          <div className="space-y-4">
            {[
              { range: '80-100', count: 145, color: 'bg-green-500' },
              { range: '60-80', count: 234, color: 'bg-yellow-500' },
              { range: '40-60', count: 189, color: 'bg-orange-500' },
              { range: '0-40', count: 67, color: 'bg-red-500' },
            ].map((item) => (
              <div key={item.range}>
                <div className="flex justify-between mb-2">
                  <span className="text-sm text-slate-300">{item.range}</span>
                  <span className="text-sm font-bold text-white">{item.count}</span>
                </div>
                <div className="w-full bg-slate-700 rounded-full h-2">
                  <div className={`${item.color} h-2 rounded-full`} style={{ width: `${(item.count / 635) * 100}%` }}></div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Trending Projects */}
      <div className="bg-gradient-to-br from-slate-800 to-slate-900 rounded-lg border border-slate-700 p-6">
        <h3 className="text-lg font-bold text-white mb-4">Top Trending Projects</h3>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-slate-700">
                <th className="px-4 py-3 text-left text-sm font-semibold text-slate-300">Rank</th>
                <th className="px-4 py-3 text-left text-sm font-semibold text-slate-300">Project</th>
                <th className="px-4 py-3 text-left text-sm font-semibold text-slate-300">Hype Score</th>
                <th className="px-4 py-3 text-left text-sm font-semibold text-slate-300">Social Mentions</th>
                <th className="px-4 py-3 text-left text-sm font-semibold text-slate-300">Trend</th>
              </tr>
            </thead>
            <tbody>
              {[
                { rank: 1, name: 'Pixel Apes', score: 92, mentions: 5234, trend: '↑ 23%' },
                { rank: 2, name: 'Solana Surfers', score: 88, mentions: 4821, trend: '↑ 18%' },
                { rank: 3, name: 'Crypto Cats', score: 85, mentions: 4102, trend: '↑ 12%' },
                { rank: 4, name: 'Polygon Punks', score: 78, mentions: 3456, trend: '↓ 5%' },
                { rank: 5, name: 'NFT Dragons', score: 72, mentions: 2987, trend: '↑ 8%' },
              ].map((item) => (
                <tr key={item.rank} className="border-b border-slate-700 hover:bg-slate-700 hover:bg-opacity-30">
                  <td className="px-4 py-3 text-white font-bold">#{item.rank}</td>
                  <td className="px-4 py-3 text-white">{item.name}</td>
                  <td className="px-4 py-3 text-green-400 font-bold">{item.score}%</td>
                  <td className="px-4 py-3 text-slate-300">{item.mentions.toLocaleString()}</td>
                  <td className="px-4 py-3 text-green-400">{item.trend}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

export default Analytics;
