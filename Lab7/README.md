# Lab 7 | Practical AI Governance
Source: https://github.com/nltk/nltk/tree/3.9.1/nltk/chat
Apache 2.0 license in original/LICENSE.txt. Adapted eliza.py to import local util.py. Original rules unchanged.
Run from Lab7 with Python 3.12. No pip installation required.

    py -3.12 -m original.eliza
    py -3.12 -m app.main
    py -3.12 demo.py
    py -3.12 -m unittest discover -s tests -v

Type quit to exit. Only use synthetic text. demo.py prints synthetic inputs and a temporary audit log. Interactive mode writes audit.jsonl.
The original uses Chat.respond to match patterns and reflect text into templates. app/main.py wraps this call with masking, review and event logging.

## Публикация в форке
На https://github.com/nltk/nltk нажми Fork → Create fork. В своём форке открой Actions и проверь, разрешены ли workflows.
Открой PowerShell в распакованной папке Lab7. Замени USERNAME на свой логин. Выполняй по одной строке.

    git clone --depth 1 https://github.com/USERNAME/nltk.git ../nltk-lab7
    cd ../nltk-lab7
    git switch -c governance-lab7
    Copy-Item -Recurse ../Lab7 ./Lab7
    New-Item -ItemType Directory -Force .github/workflows
    Copy-Item Lab7/.github/workflows/governance-checks.yml .github/workflows/
    git add Lab7 .github/workflows/governance-checks.yml
    git commit -m "Add ELIZA governance controls and tests"
    git push -u origin governance-lab7

Открой Actions → Governance checks → governance. Раскрой шаг с результатами и сделай скриншот. Для демонстрации ошибки после зелёного запуска создай отдельную ветку из governance-lab7.

    git switch -c governance-failure-demo
    (Get-Content Lab7/app/privacy.py) -replace 'EMAIL.sub\("\[EMAIL\]", text\)', 'text' | Set-Content -Encoding ascii Lab7/app/privacy.py
    git add Lab7/app/privacy.py
    git commit -m "Demonstrate failing email protection tests"
    git push -u origin governance-failure-demo
    git switch governance-lab7

Сними скриншот красного запуска. Не объединяй ветку с ошибкой. Для сдачи используй ссылку https://github.com/USERNAME/nltk/tree/governance-lab7/Lab7
