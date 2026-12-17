/* Prints the questionnaire (A4 portrait) and saves page previews. */
const { chromium } = require('playwright')
const path = require('path')
const fs = require('fs')
;(async () => {
  const b = await chromium.launch()
  const p = await b.newPage()
  const errs = []
  p.on('pageerror', (e) => errs.push(e.message))
  p.on('requestfailed', (r) => errs.push('missing ' + r.url().split('/').slice(-2).join('/')))
  await p.goto('file://' + path.join(__dirname, 'questionnaire.html'))
  await p.waitForSelector('body[data-ready]', { timeout: 60000 })
  const out = path.join(__dirname, '..')
  const file = path.join(out, 'Tiziana-Questionnaire-Public-Persona.pdf')
  await p.pdf({ path: file, format: 'A4', printBackground: true, preferCSSPageSize: true })
  console.log('ok', fs.statSync(file).size, errs)
  await b.close()
})()
