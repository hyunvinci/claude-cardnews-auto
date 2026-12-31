#!/usr/bin/env python3
"""
04_CLAUDECODEBASIC_CARDNEWS.md 의 수동 3단계(텍스트 → 이미지 → 등록정보)를 자동화.

사용법:
  cd <루트 폴더>            # 00_CARDNEWS_GUIDES/ 가 있는 폴더
  python 100_AUTOMATION_CARDNEWS/automate_cardnews.py

전제:
  - 루트 폴더의 rawdata/ 폴더에 자료 .txt 들이 있어야 함
  - 클로드코드(claude 명령) 이 PATH 에 설치되어 있어야 함
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path.cwd()
RAWDATA = ROOT / 'rawdata'
TEXT_DIR = ROOT / '01_CARDNEWS_TEXT'
IMGS_DIR = ROOT / '02_CARDNEWS_IMGS'
TEMPLATES_DIR = ROOT / '05_TEMPLATES'


def has_templates():
    """루트에 05_TEMPLATES/ 폴더가 있고 안에 파일이 하나라도 있으면 True."""
    return TEMPLATES_DIR.is_dir() and any(
        p for p in TEMPLATES_DIR.rglob('*') if p.is_file() and not p.name.startswith('.')
    )


def check_env():
    """가이드 폴더 + 클로드 명령 확인."""
    if not (ROOT / '00_CARDNEWS_GUIDES').is_dir():
        print('❌ 00_CARDNEWS_GUIDES/ 폴더가 보이지 않습니다.')
        print('   루트 폴더(00_CARDNEWS_GUIDES 가 있는 곳) 에서 실행해주세요.')
        sys.exit(1)
    try:
        subprocess.run(['claude', '--version'], capture_output=True, check=True)
    except (FileNotFoundError, subprocess.CalledProcessError):
        print('❌ claude 명령을 찾을 수 없습니다. 클로드코드 설치를 확인해주세요.')
        sys.exit(1)


def run_claude(prompt: str):
    """claude -p 한 번 호출."""
    result = subprocess.run(
        ['claude', '-p', '--dangerously-skip-permissions', prompt],
        text=True,
    )
    if result.returncode != 0:
        print(f'  ⚠ 호출 실패 (returncode={result.returncode})')


def collect_sources():
    """루트의 rawdata/ 에서 .txt 자료 모으기."""
    if not RAWDATA.is_dir():
        return []
    return sorted(RAWDATA.glob('*.txt'))


def step_text(sources):
    print(f'\n=== 1단계: 텍스트 생성 ({len(sources)} 자료) ===')
    TEXT_DIR.mkdir(exist_ok=True)
    for src in sources:
        target = TEXT_DIR / f'{src.stem}.txt'
        if target.exists():
            print(f'[TEXT] {target.name} — 이미 있음, 건너뜀')
            continue
        print(f'[TEXT] {src.name}')
        run_claude(
            f'CARDNEWS_TEXT_GUIDE.md 따라서 {src} 로 카드뉴스 문구 만들어줘. '
            f'가이드의 패턴 5종 중 자료에 가장 어울리는 패턴 하나만 골라 적용해서 '
            f'카드뉴스 텍스트 1개만 만들어줘. 결과는 {target} 로 저장.'
        )


def step_images():
    txts = sorted(TEXT_DIR.glob('*.txt'))
    print(f'\n=== 2단계: 이미지 생성 ({len(txts)} 텍스트) ===')
    IMGS_DIR.mkdir(exist_ok=True)
    for txt in txts:
        # 같은 텍스트로 이미 만든 폴더가 있으면 건너뜀
        existing = [p for p in IMGS_DIR.iterdir() if p.is_dir() and txt.stem in p.name]
        if existing:
            print(f'[IMG] {txt.name} — 이미 폴더 있음, 건너뜀')
            continue
        if has_templates():
            print(f'[IMG] {txt.name} (템플릿: {TEMPLATES_DIR.name}/)')
            design = (
                f'{TEMPLATES_DIR} 폴더의 템플릿을 기반으로 디자인 1개만 만들어줘 '
                f'(템플릿이 여러 개면 자료 톤에 가장 어울리는 템플릿 하나를 골라 적용). '
            )
        else:
            print(f'[IMG] {txt.name}')
            design = '자료 톤에 가장 어울리는 디자인 하나만 골라 1개만 만들어줘. '
        run_claude(
            f'CARDNEWS_IMG_GUIDE.md 따라서 {txt} 로 카드 이미지 만들어줘. '
            f'{design}결과는 {IMGS_DIR} 안에 폴더 하나로.'
        )


def step_registration():
    folders = [p for p in IMGS_DIR.iterdir() if p.is_dir()]
    print(f'\n=== 3단계: 등록 정보 생성 ({len(folders)} 이미지 폴더) ===')
    for folder in folders:
        if (folder / 'registration.txt').exists():
            print(f'[REG] {folder.name} — 이미 있음, 건너뜀')
            continue
        print(f'[REG] {folder.name}')
        run_claude(
            f'CARDNEWS_REG_GUIDE.md 따라서 {folder} 등록 정보 만들어줘.'
        )


def main():
    check_env()
    sources = collect_sources()
    if not sources:
        print('❌ 루트의 rawdata/ 폴더에 .txt 자료가 없습니다.')
        print('   rawdata/ 폴더를 만들고 본인 자료 .txt 들을 던져주세요.')
        sys.exit(1)

    print(f'📁 입력 자료 {len(sources)}개 발견:')
    for s in sources:
        print(f'  - {s.relative_to(ROOT)}')

    step_text(sources)
    step_images()
    step_registration()

    print('\n✓ 전체 완료')
    print(f'  📂 텍스트: {TEXT_DIR.relative_to(ROOT)}/')
    print(f'  📂 이미지: {IMGS_DIR.relative_to(ROOT)}/')


if __name__ == '__main__':
    main()
