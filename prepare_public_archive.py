from pathlib import Path
import hashlib,json,html
root=Path('.')
Path('requirements.txt').write_text('reportlab=='+__import__('reportlab').Version+'\nPyMuPDF=='+__import__('fitz').VersionBind+'\nPillow=='+__import__('PIL').__version__+'\n',encoding='utf-8')
Path('.gitignore').write_text('__pycache__/\n.venv/\n.env\n.env.*\n',encoding='utf-8')
Path('.nojekyll').touch()
Path('README.md').write_text('''# Sunny\'s Math — 제작 자료 공개 아카이브

수학 학습지 PDF, 제작용 Python 코드, 검수 이미지, 계산 기록을 모았습니다.

## 포함된 자료
- 일차방정식 100문제: A4 17쪽, 한 쪽 최대 6문제.
- 단계별 연습 1부·2부: 각각 A4 33쪽. 정수 계산, 동류항, 두 가지 일차방정식, 제곱근 연습. 유형별 한국어 설명과 한 쪽 최대 5문제.
- 숙제: 다섯 유형, 각 5문제, 총 5쪽.
- Square and Cube Roots: 영어 개념 설명 5쪽, 답이 2~20인 제곱근·세제곱근 각 19문제, 정답 2쪽. 총 15쪽.

## 재현 방법
Python 3.12와 Windows의 맑은 고딕 글꼴을 기준으로 제작했습니다.

```powershell
python -m venv .venv
.venv\\Scripts\\python -m pip install -r requirements.txt
.venv\\Scripts\\python build_equations.py
.venv\\Scripts\\python build_math_stages.py
.venv\\Scripts\\python build_roots_english.py
```

PDF는 `output/pdf/`, 검수 이미지는 `tmp/pdfs/`에 생성됩니다. 난수 시드를 고정하여 문제 순서를 재현합니다. PDF의 생성 시각 등 메타데이터 때문에 파일 해시까지 같지는 않을 수 있습니다.

다른 운영체제에서는 한국어 글꼴을 설치하고 두 스크립트의 `C:\\Windows\\Fonts\\malgun.ttf` 경로를 수정해야 합니다. 영문 루트 교재는 ReportLab 기본 글꼴을 사용합니다. 검수 이미지를 직접 열어 잘림·글꼴·수식 표시를 확인하세요.

## 제작 이력과 범위
1. 시간 계산 100문제, 2열 PDF 제작.
2. 풀이 공간을 위해 한 쪽 6문제로 수정.
3. 시간 계산을 여러 생활 상황의 문장제로 변경.
4. 정수·소수·분수를 포함한 제곱근·세제곱근 100문제 제작.
5. 일차방정식 100문제 제작.
6. 단계별 학습 수업용 2부 및 숙제 제작.
7. 제곱근·세제곱근 영어 설명 교재와 문제·정답 제작.

이 공개본에는 배포 준비 시점에 이 작업 폴더에 실제로 남아 있는 파일을 모두 포함했습니다. **1~4단계의 초기 PDF와 스크립트는 현재 폴더에 남아 있지 않아 포함하지 못했습니다.** 해당 원본을 재현했다고 주장하지 않습니다. 다른 프로젝트(예: Mercy Watson, Faust)의 자료는 이 수학 작업 범위에 포함하지 않았습니다. 대화 전문은 파일로 남아 있지 않으며 위 기록은 요청 및 제작 결과를 요약한 것입니다.

## 검증 및 알려진 사항
- 원본 스크립트에는 문항 수, 중복, A4 크기, 글자 범위 등의 검사가 포함됩니다.
- 단계별 학습 두 부의 루트 문제는 동일한 2~20의 제곱수를 쓰며 순서를 다르게 했습니다.
- 루트 19문제를 한 쪽 최대 5문제로 배치하므로 회차별 4쪽입니다. 세 회차는 12쪽입니다.
- `tmp/pdfs/math-audit.json`은 단계별 수업용 두 부의 처음 네 유형 문제와 답을 담습니다. 숙제 정답은 이 JSON에 포함되지 않습니다.
- 공개 파일 목록과 SHA-256은 `manifest.json`에 있습니다.

## GitHub Pages 배포
저장소를 public으로 만든 후 Settings → Pages에서 `main` 브랜치의 `/ (root)`를 선택하세요. 루트 `index.html`이 PDF 목록과 재현 방법을 제공합니다.
''',encoding='utf-8')
files=[p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts and p.name not in ['manifest.json','index.html']]
manifest=[{'path':p.as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(files)]
Path('manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
pdfs=list(Path('output/pdf').glob('*.pdf'))
items=''.join('<li><a href="'+html.escape(p.as_posix())+'">'+html.escape(p.name)+'</a></li>' for p in sorted(pdfs))
Path('index.html').write_text('''<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sunny's Math · 학습지 아카이브</title><style>body{font-family:system-ui,sans-serif;max-width:900px;margin:60px auto;padding:0 24px;color:#17324d;line-height:1.8}h1{font-size:2.8rem}a{color:#165ab0}li{margin:14px 0}section{border-top:1px solid #ccd8e1;margin-top:35px;padding-top:20px}small{color:#536576}</style><h1>Sunny's Math</h1><p>수학 학습지 · 제작 코드 · 검수 자료 공개 아카이브</p><section><h2>PDF 다운로드</h2><ul>'''+items+'''</ul></section><section><h2>직접 재현하기</h2><p>Python 3.12에서 requirements.txt의 패키지를 설치하고 세 제작 스크립트를 실행하세요. 한국어 자료는 Windows 맑은 고딕 글꼴을 사용합니다.</p><ul><li><a href="README.md">제작 이력과 전체 재현 안내</a></li><li><a href="build_equations.py">일차방정식 제작 코드</a></li><li><a href="build_math_stages.py">단계별 연습·숙제 제작 코드</a></li><li><a href="build_roots_english.py">영문 제곱근·세제곱근 제작 코드</a></li><li><a href="requirements.txt">필수 패키지 버전</a></li><li><a href="manifest.json">파일 목록·SHA-256</a></li><li><a href="tmp/pdfs/math-audit.json">단계별 수업용 문제·정답 기록</a></li></ul></section><section><h2>아카이브 범위</h2><p>현재 작업 폴더에 남아 있는 PDF 5개와 제작 코드 및 검수 자료를 포함했습니다. 이전 시간 계산 학습지와 초기 루트 100문제의 원본은 현재 폴더에 없어 포함되지 않았습니다. 상세 범위와 한계는 재현 안내에 기록했습니다.</p></section></html>''',encoding='utf-8')
print('Prepared',len(files),'files plus manifest and website.')
