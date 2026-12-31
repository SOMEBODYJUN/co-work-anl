// The same installed Texo application serves people and unattended, local CLI calls.
const [pkg, url, file, pageNumber] = process.argv.slice(2)
const { chromium } = require(pkg)
const path = require('node:path')
async function run() {
  const options = process.platform === 'win32'
    ? { channel: 'msedge', headless: true }
    : { executablePath: process.env.CHROMIUM, headless: true }
  const browser = await chromium.launch(options)
  try {
    const page = await browser.newPage({ locale: 'zh-CN' })
    const origin = new URL(url).origin
    await page.route('**/*', route => {
      const u = new URL(route.request().url())
      return u.origin === origin || u.protocol === 'data:' ? route.continue() : route.abort()
    })
    await page.goto(url)
    await page.locator('[data-model=ready]').waitFor({ timeout: 60000 })
    if (path.extname(file).toLowerCase() === '.pdf') {
      await page.locator('input[data-pdf]').setInputFiles(file)
      const field = page.locator('input[data-page]')
      await field.fill(pageNumber)
      await field.press('Enter')
      await page.locator('[data-crop]').click()
    } else {
      await page.locator('#image-uploader input[type=file]').setInputFiles(file)
    }
    await page.locator('[data-result=done],[data-result=error]').waitFor({ timeout: 90000 })
    if (await page.locator('[data-result=error]').count()) throw new Error('未识别出公式')
    const tex = await page.locator('textarea:visible').first().inputValue()
    if (!tex.trim()) throw new Error('模型输出为空')
    process.stdout.write(tex)
  } finally { await browser.close() }
}
run().catch(e => { console.error(e.message); process.exitCode = 1 })
