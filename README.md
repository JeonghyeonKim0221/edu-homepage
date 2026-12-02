# 배움의 기록 — GitHub Pages 전용 V2.0

기존 디자인을 유지한 HTML/CSS/JavaScript 기반 개인 교육 연구 홈페이지입니다. Netlify, 외부 CMS, 별도 데이터베이스는 사용하지 않습니다. GitHub Actions에서 Python 표준 라이브러리만 사용하여 게시글 목록을 자동 생성하고 GitHub Pages에 배포합니다.

## 1. 최초 배포

1. https://github.com/new 에서 `본인아이디.github.io` 이름으로 Public 저장소를 생성합니다. GitHub Free에서 공개 Pages를 운영하려면 공개 저장소를 사용하세요. 기존 저장소를 사용해도 됩니다(주소: `https://아이디.github.io/저장소명/`). 기본 브랜치는 `main`으로 설정합니다.
2. 압축을 풀고 **압축 안의 파일과 하위 폴더 전체**를 저장소 루트에 올립니다. `index.html`, `posts/`, `data/`, `editor/`, `tools/`, `.github/workflows/deploy.yml`이 동일한 저장소 루트에 있어야 합니다. `.github`와 `.nojekyll`, `.gitignore` 등 점으로 시작하는 파일도 포함하세요. GitHub Desktop으로 저장소를 복제한 후 복사해 Commit to main → Push origin 하는 것을 권장합니다. 웹에서 업로드할 경우 숨김 파일 누락 여부를 확인하세요. 누락 시 Add file → Create new file에서 `.github/workflows/deploy.yml`이라는 전체 경로를 입력한 뒤 제공된 파일 내용을 붙여 넣을 수 있습니다.
3. 저장소 Settings → Pages → Build and deployment → Source를 **GitHub Actions**로 선택합니다. Deploy from a branch가 아닙니다.
4. 저장소 Actions → Publish education portfolio → Run workflow → main → Run workflow를 실행합니다. 업로드 직후 자동 실행이 실패했더라도 Pages 설정 후 다시 실행하면 됩니다. Actions 탭에서 완료 여부를 확인하세요. 필요 시 Settings → Actions에서 Actions 사용이 허용되어 있는지 확인합니다.
5. Settings → Pages에 표시된 주소를 방문합니다. 이후 main 브랜치에 커밋할 때 자동 배포됩니다. 본인 계정의 실제 주소는 저장소 생성 후 확인할 수 있습니다.

공식 안내: https://docs.github.com/ko/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages

## 2. 콘텐츠 업데이트

- 사이트 주소 뒤에 `editor/`를 붙여 콘텐츠 편집기를 엽니다. 예: `https://아이디.github.io/editor/` 또는 `https://아이디.github.io/저장소명/editor/`.
- 연구, 수업, 연수, 교육 도구, 생각의 기록 중 선택합니다. 제목, 영문 ID, 날짜, 분류, 요약, 본문을 입력합니다. **게시글 Markdown 다운로드** 버튼으로 파일 한 개를 생성합니다.
- 생성된 `.md`를 GitHub 저장소의 `posts/` 폴더에 업로드하고 main에 커밋합니다. Actions가 목록 JSON을 생성하고 본문을 배포합니다. 별도 목록 파일 편집은 필요 없습니다.
- 기존 글 수정: 편집기에서 글을 선택해 수정하고 같은 파일명으로 `posts/`의 파일을 교체합니다. 전체 게시글의 ID는 서로 달라야 합니다. 파일을 삭제하면 다음 배포에서 목록에서도 제거됩니다. 여러 글을 한 번에 업로드할 수 있습니다.
- 분류 이동은 원본 Markdown 파일의 `section`을 수정합니다. 게시글 초안은 메타데이터에 `"draft": true`를 넣으면 배포 결과에서 제외됩니다. 단, 공개 저장소 원본은 누구나 볼 수 있으므로 민감한 초안에는 적합하지 않습니다.
- 소개와 경력은 편집기에서 각각 `profile.json`, `career.json`을 내려받아 `data/` 폴더의 기존 파일을 교체합니다. 여러 경력을 바꿀 때는 먼저 배포 후 새로고침하여 최신 파일을 불러오세요. 연구 분야 카드 등은 `data/profile.json`의 `fields`를 직접 수정할 수 있습니다.
- 사진과 PDF를 각각 `images/`, `files/`에 올리고 `images/example.jpg`, `files/example.pdf`와 같이 상대 경로를 입력하세요. 글 작성 도중 파일 다운로드만으로 게시되는 것은 아니며 GitHub 커밋이 필요합니다.

편집기는 공개 정적 도구입니다. 로그인 및 GitHub 직접 쓰기 기능은 없습니다. 검색엔진 제외 메타 태그를 적용했지만 접근 제한이 아닙니다. 비밀번호나 토큰을 입력할 필요가 없습니다.

## 3. 파일 관리 구조

- `posts/*.md`: 글의 정보와 본문을 한 파일에 저장합니다. 첫 `---` 구간은 JSON 메타데이터입니다(일반 YAML이 아님). 기존 파일 형식을 참고하거나 편집기를 이용하세요.
- `data/profile.json`, `data/career.json`: 소개와 경력 원본 데이터
- `editor/`: 콘텐츠 파일 생성 도구
- `images/`, `files/`: 공개 사진 및 PDF
- `index.html`, `style.css`, `script.js`: 디자인 및 화면 기능
- `tools/build.py`: 게시글 목록 생성 및 공개용 `_site/` 구성
- `.github/workflows/deploy.yml`: GitHub Pages 자동 배포
- `_site/`: 자동 생성 결과물. GitHub에 올리거나 직접 수정할 필요가 없습니다.

## 4. 로컬 미리 보기

Python 3 설치 후 압축을 풀고 해당 폴더에서 아래 명령을 실행합니다.

```sh
python tools/build.py
python -m http.server 8000 --directory _site
```

브라우저에서 http://localhost:8000/ 에 접속합니다. 원본 index.html을 더블 클릭하면 데이터 파일을 불러오지 못할 수 있습니다. 게시글을 수정하면 첫 명령을 다시 실행하세요.

## 5. 공개 전 확인

기존 버전의 교육 철학, 연구 및 강의 이력 등 7개 게시글을 그대로 이전했습니다. 내용은 공개 전 검토가 필요한 초안입니다. 이메일, 프로필 사진, 실제 웹앱 주소는 비어 있습니다. 학생 실명, 사진, 미공개 연구 자료, 비밀 토큰은 공개 저장소에 넣지 마세요. 삭제해도 Git 이력에 남을 수 있습니다. GitHub Free의 공개 저장소에는 소스 코드도 공개됩니다.

현재 게시글은 해시 주소 기반이므로 링크 공유는 가능하지만 개별 게시글의 검색엔진 최적화와 SNS 미리보기는 제한적입니다. GitHub Pages는 정적 호스팅으로 서버 기반 관리자 로그인이나 문의 데이터 저장은 구현하지 않았습니다.
