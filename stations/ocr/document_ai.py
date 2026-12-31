"""Google Document AI Enterprise OCR v2. Preview locally unless --send is explicit."""
import argparse
import base64
import json
from pathlib import Path
import re
import subprocess
import urllib.error
import urllib.request


def parse(document):
    for page in document.get('pages', []):
        for element in page.get('visualElements', []):
            if element.get('type') != 'math_formula':
                continue
            layout = element['layout']
            anchor = layout['textAnchor']
            latex = anchor.get('content') or ''.join(
                document['text'][int(part.get('startIndex', 0)):int(part['endIndex'])]
                for part in anchor.get('textSegments', []))
            if latex.strip():
                yield {'page': page.get('pageNumber'), 'latex': latex.strip(),
                       'box': layout.get('boundingPoly'), 'confidence': layout.get('confidence')}


def prepare(path, page):
    if not path.is_file() or not (0 < path.stat().st_size <= 15 * 1024**2):
        raise ValueError('请提交单个不超过 15 MiB 的文件。')
    raw = path.read_bytes()
    options = {'ocrConfig': {'premiumFeatures': {'enableMathOcr': True}}}
    if raw.startswith(b'%PDF-'):
        mime = 'application/pdf'
        options['individualPageSelector'] = {'pages': [page]}
    elif raw.startswith(b'\x89PNG\r\n\x1a\n'):
        mime = 'image/png'
    elif raw.startswith(b'\xff\xd8\xff'):
        mime = 'image/jpeg'
    else:
        raise ValueError('本入口支持 PNG、JPEG 和 PDF。')
    if page < 1 or (page != 1 and mime != 'application/pdf'):
        raise ValueError('请检查页码，图片仅支持第 1 页。')
    return {'rawDocument': {'mimeType': mime, 'content': base64.b64encode(raw).decode('ascii')},
            'processOptions': options}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('document', type=Path)
    parser.add_argument('--location', choices=['us', 'eu'])
    parser.add_argument('--page', type=int, default=1)
    parser.add_argument('--project')
    parser.add_argument('--processor')
    parser.add_argument('--gcloud', type=Path)
    parser.add_argument('--send', action='store_true', help='Transmit the whole file to the specified billable Google Cloud processor.')
    parser.add_argument('--out', type=Path, help='New JSON file for the requested formulas and coordinates')
    args = parser.parse_args()
    body = prepare(args.document, args.page)
    print(f"选择第 {args.page} 页。若提交，将上传整个文件 {args.document.name}，共 {args.document.stat().st_size} 字节。")
    print('Enterprise Document OCR v2 基础处理和 Math OCR 附加功能分别计费。请先确认项目、区域、预算、授权及数据许可。')
    if not args.send:
        print('本地预览完成，未读取凭据，未发送文档。')
        return
    if not (args.location and re.fullmatch('[a-z0-9-]+', args.project or '')
            and re.fullmatch('[A-Za-z0-9_-]+', args.processor or '')):
        parser.error('请指定 --project、--processor 和 --location。')
    if not args.gcloud or not args.gcloud.is_absolute() or not args.gcloud.is_file():
        parser.error('请用 --gcloud 指定可信 Google Cloud CLI 的绝对路径。')
    if args.out and (args.out.exists() or not args.out.parent.is_dir()):
        parser.error('请指定已有文件夹中的一个新文件。')
    url = (f'https://{args.location}-documentai.googleapis.com/v1/projects/{args.project}'
           f'/locations/{args.location}/processors/{args.processor}:process')
    auth = subprocess.check_output([args.gcloud, 'auth', 'print-access-token'], timeout=60).decode('ascii').strip()
    request = urllib.request.Request(url, data=json.dumps(body).encode('utf-8'), headers={
        'Authorization': 'Bearer ' + auth, 'Content-Type': 'application/json',
        'x-goog-user-project': args.project})
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=120) as response:
            results = list(parse(json.load(response)['document']))
    except urllib.error.HTTPError as exc:
        raise SystemExit(f'Google Cloud 返回 HTTP {exc.code}。请在项目中核对处理器版本、权限和费用。') from None
    except (urllib.error.URLError, TimeoutError):
        raise SystemExit('网络未返回完整结果。可能已计费，请先核对项目请求记录。') from None
    if not results:
        raise SystemExit('服务未返回识别到的数学公式。')
    if args.out:
        with args.out.open('x', encoding='utf-8') as stream:
            json.dump(results, stream, indent=2, ensure_ascii=False)
    for item in results:
        print(item['latex'])


if __name__ == '__main__':
    main()
