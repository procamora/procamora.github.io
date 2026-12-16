# Local workflow. CI runs the same checks (.github/workflows/checks.yml).
.PHONY: help setup serve build check secrets images links workflows update-theme

help:
	@echo "make setup         enable the pre-commit hook (once per clone)"
	@echo "make serve         local preview with drafts on http://localhost:1313"
	@echo "make build         production build into ./public"
	@echo "make check         secrets + image metadata + build + internal links + workflows"
	@echo "make update-theme  update the Stack theme to its latest version"

setup:
	git config core.hooksPath .githooks
	@command -v gitleaks >/dev/null || echo "Missing: brew install gitleaks"
	@command -v exiftool >/dev/null || echo "Missing: brew install exiftool"
	@test -f $(HOME)/.config/gitleaks/homelab.toml || echo "Optional: ~/.config/gitleaks/homelab.toml (exact homelab data, local only)"

serve:
	HUGO_PRIVACY_GOOGLEANALYTICS_DISABLE=true hugo server --buildDrafts --buildFuture --bind 127.0.0.1

build:
	hugo --gc --minify --cleanDestinationDir

# Commits not yet in main (what a PR dev -> main would contain) + staged changes.
secrets:
	gitleaks git --redact --no-banner --config .gitleaks.toml --log-opts="$$(git merge-base origin/main HEAD)..HEAD" .
	gitleaks git --pre-commit --staged --redact --no-banner --config .gitleaks.toml .

# No GPS, camera, dates or author in any published image.
images:
	python3 -I scripts/check-image-metadata.py

links: build
	lychee --offline --no-progress --root-dir $(CURDIR)/public --exclude-path public/extra 'public/**/*.html'

workflows:
	zizmor --persona=regular --min-severity=medium .github/

check: secrets images links workflows

update-theme:
	hugo mod get -u github.com/CaiJimmy/hugo-theme-stack/v4
	hugo mod tidy
