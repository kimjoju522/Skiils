# 한국어 상황별 디자인 선택표

한국어로 PPT·발표자료·카드뉴스를 요청받으면 생성 전에 이 표로 상황을 판단한다. 고른 상황의 스타일 루트와 덱 루트를 **명시적 템플릿 사용**으로 Generate Stage 1에 넘긴다. 루트는 모두 `templates/local/*_index.json`에 등록되어 있다.

## 상황 6개

| 상황 | 보는 사람 | 어울리는 예 | 스타일 루트 | 덱 루트 | 캔버스 |
| --- | --- | --- | --- | --- | --- |
| 1. 대외활동 성과발표 | 기관 담당자, 운영진, 동기 | 서포터즈 해단식, 기자단 활동 보고, 프로젝트 결과 보고 | `${SKILL_DIR}/templates/local/styles/kr-activity-report` | `${SKILL_DIR}/templates/local/decks/kr-activity-report` | ppt169 |
| 2. 공모전·제안 | 심사위원 | 아이디어 공모전 본선, 해커톤 피칭, 기획안·사업계획서 | `${SKILL_DIR}/templates/local/styles/kr-contest-pitch` | `${SKILL_DIR}/templates/local/decks/kr-contest-pitch` | ppt169 |
| 3. 학교 수업발표 | 교수님, 수강생 | 팀플·조별과제 발표, 기말 발표, 세미나, 졸업발표 | `${SKILL_DIR}/templates/local/styles/kr-class-presentation` | `${SKILL_DIR}/templates/local/decks/kr-class-presentation` | ppt169 |
| 4. 동아리·모임 소개 | 신입 회원 | 동아리 신입 설명회, 학회 리크루팅, 모임 OT | `${SKILL_DIR}/templates/local/styles/kr-club-intro` | `${SKILL_DIR}/templates/local/decks/kr-club-intro` | ppt169 |
| 5. 포트폴리오 | 면접관, 채용 담당자 | 취업·인턴 포트폴리오, 면접 자기소개, 대외활동 지원 | `${SKILL_DIR}/templates/local/styles/kr-portfolio` | `${SKILL_DIR}/templates/local/decks/kr-portfolio` | ppt169 |
| 6. 카드뉴스 1:1 | 네이버 블로그 독자(가끔 인스타 팔로워) | 정보·꿀팁 카드뉴스, 블로그 본문 이미지, 인스타 캐러셀 | `${SKILL_DIR}/templates/local/styles/kr-cardnews` | `${SKILL_DIR}/templates/local/decks/kr-cardnews` | moments (1080×1080) |

## 인식 키워드

사용자가 이 말을 쓰면 해당 상황으로 판단한다. 명령어가 아니라 판단 단서다. 사용자가 계속 추가할 수 있다.

| 상황 | 키워드 |
| --- | --- |
| 1. 성과 발표 | 성과발표, 성과보고, 결과보고, 결과발표, 활동보고, 활동보고서, 최종보고, 대외활동, 서포터즈, 기자단, 홍보대사, 앰배서더, 해단식, 수료식, KPI, 성과 |
| 2. 공모전·제안 | 공모전, 경진대회, 해커톤, 아이디어 공모, 피칭, 피치덱, 제안, 제안서, 기획안, 사업계획서, 창업, 심사, 본선, 예선 |
| 3. 수업 발표 | 학교, 수업, 강의, 과제, 과제발표, 조별과제, 팀플, 팀프로젝트, 기말, 중간, 발표수업, 리포트, 레포트, 연구, 논문, 세미나, 교수님, 전공, 교양, 졸업작품, 졸업발표 |
| 4. 동아리·모임 소개 | 동아리, 소모임, 학회, 모임, 커뮤니티, 크루, 신입, 신입생, 신입 모집, 모집, 리크루팅, 설명회, OT, 오리엔테이션, 회원 모집, 동아리 소개 |
| 5. 포트폴리오 | 포트폴리오, 포폴, 자기소개, 자소서, 면접, 취업, 인턴, 지원, 경력, 이력, 작업물, 프로필 |
| 6. 카드뉴스 | 카드뉴스, 블로그, 네이버 블로그, 블로그 포스팅, 블로그 이미지, 인스타, 인스타그램, 피드, 게시물, SNS, 정사각형, 캐러셀, 정보 공유 |

## 판단 규칙

- 키워드가 한 상황에만 걸리면 그 상황을 제안하고 한 번 확인받는다. 사용자가 "○○ 디자인으로"라고 직접 지정하면 확인 없이 진행한다.
- 여러 상황에 걸리면 더 구체적인 쪽을 제안하되 다른 후보도 함께 보여 준다.
  - 예: "학교 동아리 신입 설명회 PPT"는 학교(수업)와 동아리가 둘 다 걸리지만, 보는 사람이 신입 회원이므로 **4. 동아리**를 제안하고 3. 수업을 후보로 함께 보여 준다.
  - 예: "대외활동 공모전 본선"은 **2. 공모전**을 제안한다.
- 키워드는 단서일 뿐이다. 문장 전체에서 보는 사람과 목적이 다르게 드러나면 그쪽을 따른다.
- 아무 키워드도 없거나 "발표", "PPT"처럼 일반적인 말뿐이면 6개 메뉴와 "템플릿 없이 자유 디자인"을 함께 보여 준다.
- 사용자가 새 표현을 쓰고 상황을 골랐다면, 그 표현을 위 키워드 표에 추가할지 물어본다.

## 카드뉴스 문구

- 기본은 네이버 블로그용이다: 표지 아래 `KEEP READING ↓`, 마지막 장 `공감` · `이웃 추가`.
- 인스타그램용이라고 하면 `SWIPE →`, `저장` · `팔로우`로 바꾼다.
- 본문은 한 장에 3줄 이내. 번호 카드는 내용 수만큼 복제한다.

## 업데이트할 때

`update_repo.py`는 `templates/local/`을 지우지 않는다. 다만 ZIP으로 새로 설치하는 경우에는 이 폴더를 새 폴더로 직접 옮겨야 한다(업데이트 안내 3번). 옮기기 전에 `templates/local/` 전체를 백업해 둔다. `SKILL.md`에서 바꾼 곳은 `<!-- kr-situations:start -->` ~ `<!-- kr-situations:end -->` 단락 하나이므로, 원본을 업데이트한 뒤 이 단락만 다시 붙이면 된다.

## 다시 만들기

덱 SVG는 `templates/local/tools/build_kr_*.py`로, 장식 이미지는 `templates/local/tools/make_assets.py <deck_id>`로, 미리보기는 `templates/local/tools/render_deck_preview.py <deck_root> <out.png>`로 다시 만든다. 저장소 루트에서 실행한다.
