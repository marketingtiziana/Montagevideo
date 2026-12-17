/* Renders all visuals. Usage: node render-visuals.cjs [dirId] [stage]   e.g. node render-visuals.cjs A   |   node render-visuals.cjs all 2 */
const { chromium } = require('playwright')
const path = require('path')
const fs = require('fs')
const ONLY = process.argv[2] && process.argv[2] !== 'all' ? process.argv[2] : null
const STAGES = process.argv[3] ? [+process.argv[3]] : [1, 2]
const IDS = ["p01","p02","p03","p04","p05","p06","p07","p08","p09","p10","p11","p12","p13","p14","p15","p16","p17","p18","p19","p20","p21","p22","p23","p24","p25","p26","p27","p28","p29","p30","p31","p32","p33","p34","p35","p36","p37","p38","p39","p40","p41","p42","p43","p44","p45","p46","p47","p48","p49","p50","p51","p52","p53","p54","p55","p56","p57","p58","p59","p60","p61","p62","p63","p64"]
;(async () => {
  const b = await chromium.launch()
  for (const stage of STAGES) for (const id of ONLY ? [ONLY] : IDS) for (const scale of [1]) {
    const p = await b.newPage({ viewport: { width: 2100, height: 1400 }, deviceScaleFactor: scale })
    const errs = []
    p.on('pageerror', (e) => errs.push(e.message))
    p.on('requestfailed', (r) => errs.push('missing ' + r.url().split('/').slice(-3).join('/')))
    await p.goto('file://' + path.join(__dirname, 'visuals-allpal.html') + `?stage=${stage}&v=${id}`)
    await p.waitForSelector('body[data-ready]', { timeout: 180000 })
    await p.waitForTimeout(600)
    const list = await p.$$eval('[data-out]', (els) => els.map((e) => [e.dataset.out, +e.dataset.scale]))
    const els = await p.$$('[data-out]')
    let n = 0
    for (let i = 0; i < list.length; i++) {
      const [out, s] = list[i]
      if (s !== scale) continue
      const file = path.join(__dirname, '..', out)
      fs.mkdirSync(path.dirname(file), { recursive: true })
      await els[i].screenshot(out.endsWith('.png') ? { path: file, omitBackground: true } : { path: file, type: 'jpeg', quality: 84 })
      n++
    }
    if (n) console.log(`stage ${stage} ${id} x${scale}: ${n}`, errs.length ? errs.slice(0, 4) : '')
    await p.close()
  }
  await b.close()
})()
