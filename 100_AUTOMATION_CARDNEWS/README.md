# 100_AUTOMATION_CARDNEWS

04 카드뉴스 가이드의 **수동 3단계** (텍스트 → 이미지 → 등록정보) 를 한 번에 자동 실행하는 파이썬 스크립트.

## 사용법

루트 폴더(`00_CARDNEWS_GUIDES/` 가 있는 곳) 에서:

```bash
python 100_AUTOMATION_CARDNEWS/automate_cardnews.py
```

## 전제

- 루트 폴더의 `rawdata/` 안에 본인 `.txt` 자료
- `claude` 명령이 설치되어 있어야 함 (클로드코드)
- 이미 만들어진 결과는 건너뜀 (중복 호출 방지)
- (선택) 루트에 `05_TEMPLATES/` 폴더가 있으면 그 안의 템플릿을 기반으로 디자인

## 결과

- `01_CARDNEWS_TEXT/` — 자료 1개당 가장 적합한 패턴 1개로 만든 카드 문구 .txt 1개
- `02_CARDNEWS_IMGS/` — 텍스트 1개당 디자인 1개 (가장 적합한 디자인, 또는 `05_TEMPLATES/` 템플릿 기반) = 카드 이미지 폴더 1개 + registration.txt

## 자세한 흐름

`05_CLAUDECODEBASIC_CARDNEWS_AUTOMATION.md` 참고.
