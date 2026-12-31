'use strict'
const control = document.querySelector('#size')
const chart = new G2.Chart({ container: 'chart', autoFit: true })
async function draw() {
  const n = Number(control.value)
  const observations = [2, 3, 6, 9]
  let ways = new Map([[0, 1]])
  for (let i = 0; i < n; ++i) {
    const next = new Map()
    for (const [sum, count] of ways) {
      for (const x of observations) next.set(sum + x, count + (next.get(sum + x) || 0))
    }
    ways = next
  }
  const cases = 4 ** n
  const data = Array.from(ways, ([sum, count]) => ({ 均值: sum / n, 概率: count / cases }))
  const se = Math.sqrt(data.reduce((total, row) => total + row.概率 * (row.均值 - 5) ** 2, 0))
  document.querySelector('#n').textContent = String(n)
  document.querySelector('output').textContent = cases.toLocaleString('zh-CN') + ' 种有序结果　标准误 ' + se.toFixed(6)
  chart.options({
    type: 'point', data, animate: false, encode: { x: '均值', y: '概率', shape: 'point', size: 5 },
    scale: { x: { domain: [1.8, 9.2] }, y: { domain: [0, 0.27] } },
    axis: { x: { title: '重抽样本的均值' }, y: { title: '出现概率', labelFormatter: d => (d * 100).toFixed(0) + '%' } },
    style: { fill: '#127568', stroke: '#0c5145', lineWidth: 1 }
  })
  await chart.render()
}
control.addEventListener('input', draw)
draw()
