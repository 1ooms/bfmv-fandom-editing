from mwclient import page
from mwclient.errors import APIError
from mwcleric.errors import RetriedLoginAndStillFailed
import time


def get_page(site, page_name):
    page_to_edit = page.Page(site=site, name=page_name)
    return page_to_edit


def check_live_section_number(page_text):
    section_headers = []
    for line in page_text:
        if line.startswith("=="):
            section_headers.append(line)
    try:
        live_section_index = section_headers.index("== Live ==") + 1
        if live_section_index == len(section_headers):
            live_is_last_section = True
        else:
            live_is_last_section = False
        return live_is_last_section, live_section_index
    except ValueError:
        try:
            live_section_index = section_headers.index("==Live==") + 1
            if live_section_index == len(section_headers):
                live_is_last_section = True
            else:
                live_is_last_section = False
            return live_is_last_section, live_section_index
        except ValueError:
            print("\"Live\" section not found.")
            return False, 0


def modify_page(fandom_client, page_to_edit, edited_text, section_to_edit):
    summary = 'Bot edit'

    while True:
        try:
            fandom_client.save(
                page=page_to_edit,
                text=edited_text,
                summary=summary,
                section=section_to_edit
            )
            print(f"Editing {page_to_edit.page_title} was a success.")
            break
        except APIError as e:
            if e.code == 'ratelimited':
                print("Rate limited. Waiting 60 seconds...")
                time.sleep(60)
                continue
            print(f"Section {section_to_edit} not found.")
            break
        except RetriedLoginAndStillFailed as e:
            if 'ratelimited' in str(e):
                print("Rate limited (caught via RetriedLoginAndStillFailed). Waiting 60 seconds...")
                time.sleep(60)
                continue
            raise e


def page_editor_main(fandom_client, site, page_name, new_section):
    print("Editing song page: " + page_name + "\n")
    page_to_edit = get_page(site, page_name)
    page_text = page_to_edit.text().split("\n")
    live_is_last_section, live_section_index = check_live_section_number(page_text)

    if live_section_index != 0:
        live_section_text = page_to_edit.text(section=live_section_index).split("\n")
        lines_to_keep = []
        always_keep_lines = []

        for line in live_section_text:
            clean_line = line.strip()
            if clean_line.startswith("{{Live|") or clean_line.startswith("B"):
                continue
            if live_is_last_section and (clean_line.startswith("[[Category:") or clean_line.startswith("Bullet For My Valentine have never played this song live.")):
                always_keep_lines.append(clean_line)
                continue

            if clean_line and not clean_line.startswith("=="):
                lines_to_keep.append(clean_line)

        new_section_final = (
                new_section +
                "\n\n" +
                "\n".join(lines_to_keep) +
                "\n\n" +
                "\n".join(always_keep_lines)
        )
        modify_page(fandom_client, page_to_edit, new_section_final, live_section_index)
    else:
        print("Skipping song.")
