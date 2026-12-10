/* Prints book.html to ../final-pdf (full book + 1-page identity sheet), exports diagrams to ../schemas, saves page previews. */
const { chromium } = require('playwright')
const path = require('path')
const fs = require('fs')
;(async () => {
  const b = await chromium.launch()
  const p = await b.newPage({ viewport: { width: 1700, height: 1200 }, deviceScaleFactor: 2 })
  const errs = []
  p.on('pageerror', (e) => errs.push(e.message))
  p.on('requestfailed', (r) => errs.push('missing ' + r.url().split('/').slice(-2).join('/')))
  await p.goto('file://' + path.join(__dirname, 'book.html'))
  await p.waitForSelector('body[data-ready]', { timeout: 120000 })
  await p.waitForTimeout(800)
  const over = await p.$$eval('.page', (pages) => pages.map((pg, i) => {
    const r = pg.getBoundingClientRect(), bad = []
    pg.querySelectorAll('*').forEach((el) => {
      if (el.closest('svg') || el.closest('.foot')) return
      const q = el.getBoundingClientRect()
      if (q.width && (q.bottom > r.bottom - 16 || q.right > r.right + 1)) bad.push((el.className || el.tagName) + ' ' + Math.round(q.bottom - r.bottom))
    })
    return bad.length ? `p${i + 1}: ${bad.slice(0, 2).join(' | ')}` : null
  }).filter(Boolean))
  const out = path.join(__dirname, '..', 'final-pdf'), ap = path.join(out, 'apercu'), sch = path.join(__dirname, '..', 'schemas')
  fs.mkdirSync(ap, { recursive: true }); fs.mkdirSync(sch, { recursive: true })
  await p.pdf({ path: path.join(out, 'Tiziana-The-International-Principal-Persona-Book.pdf'), width: '297mm', height: '210mm', printBackground: true, preferCSSPageSize: true })
  const pages = await p.$$('.page')
  for (let i = 0; i < pages.length; i++) await pages[i].screenshot({ path: path.join(ap, `page-${String(i + 1).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 78 })
  for (const el of await p.$$('[data-schema]')) {
    const n = await el.getAttribute('data-schema')
    await el.screenshot({ path: path.join(sch, n + '.png'), omitBackground: true })
    fs.writeFileSync(path.join(sch, n + '.svg'), await el.evaluate((e) => e.outerHTML.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"')))
  }
  await p.evaluate(() => document.querySelectorAll('.page').forEach((pg) => { if (pg.id !== 'fiche') pg.style.display = 'none' }))
  await p.pdf({ path: path.join(out, 'Tiziana-Fiche-Identite-1-page.pdf'), width: '297mm', height: '210mm', printBackground: true, preferCSSPageSize: true })
  console.log('pages', pages.length, '\noverflow', over, '\nerrors', [...new Set(errs)].slice(0, 10))
  await b.close()
})()
