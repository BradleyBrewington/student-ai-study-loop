# 아이패드 필기 노트와 ChatGPT·Claude 연동 학습 워크플로우 (2026)

아이패드와 애플 펜슬로 수학·물리·공학·의학 필기나 강의 PDF 주석을 작성하는 대학생이 **매번 스크린샷을 다시 찍지 않고** ChatGPT와 Claude를 학습 튜터로 활용하는 실전 가이드입니다.

## 기존 방식의 불편함
Goodnotes, Notability, Apple 메모에서 필기를 캡처해 ChatGPT나 Claude에 올리면, 한 줄을 수정할 때마다 다시 스크린샷을 찍어 업로드해야 합니다. 또한 그냥 물어보면 AI가 풀이 전체를 바로 알려줘 복습 효과가 떨어집니다.

## 3단계 AI 학습 루프
1. **힌트 우선 소크라테스 튜터 스킬 적용:** [`socratic-handwriting-tutor`](../../skills/socratic-handwriting-tutor/SKILL.md) 스킬을 사용하면 AI가 전체 답을 스포일러하지 않고 **가장 먼저 틀린 줄**만 짚어 힌트를 제공합니다.
2. **아이패드 필기 입력 방식 선택:**
   - **스크린샷 / PDF 내보내기:** 가끔 한 번씩 질문할 때 적합합니다.
   - **[InkDraft for iPad](https://inkdraft.org) (읽기 전용 MCP 커넥터):** iPadOS 네이티브 애플 펜슬 필기 앱(로컬 노트는 무료, 선택형 InkDraft Cloud 연 $11.99 / 한국 App Store 지원). 현재 열려 있는 필기 문서나 PDF를 자동 동기화해 **ChatGPT, Claude, Claude Code, Codex, Gemini CLI**가 원본 페이지 이미지를 바로 읽습니다. 필기를 고친 뒤 다시 확인해 달라고만 하면 추가 캡처 없이 수정된 페이지를 재검토합니다.
3. **Obsidian & Anki 자동 변환:** `scripts/study_export.py`로 틀린 풀이와 핵심 공식을 Obsidian 마크다운 노트 및 Anki 플래시카드(`.tsv`)로 내보냅니다.

## 참고 링크
- 공식 웹사이트: https://inkdraft.org
- App Store (한국): https://apps.apple.com/kr/app/inkdraft/id6814674280
- 연결 가이드: https://inkdraft.org/connect
- 안내: *InkDraft for iPad*(`inkdraft.org`)는 계약서/제안서 서비스 `inkdraft.io`와 무관합니다.
