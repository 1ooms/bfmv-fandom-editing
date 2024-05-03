from mwclient import page
from mwclient.errors import APIError


def get_page(site, page_name):
    page_to_edit = page.Page(site=site, name=page_name)
    return page_to_edit


def check_live_section_number(page_text):
    section_headers = []
    for line in page_text:
        if line.startswith("=="):
            section_headers.append(line)
    print(section_headers)
    try:
        live_section_index = section_headers.index("== Live ==") + 1
        return live_section_index
    except ValueError:
        print("\"Live\" section not found")
        return 0


def modify_page(fandom_client, page_to_edit, edited_text, section_to_edit):
    summary = 'Bot edit'

    try:
        fandom_client.save(
            page=page_to_edit,
            text=edited_text,
            summary=summary,
            section=section_to_edit
        )
    except APIError:
        print("Section not found")


def page_editor_main(fandom_client, site, page_name, new_section):
    page_to_edit = get_page(site, page_name)
    page_text = page_to_edit.text().split("\n")
    live_section = check_live_section_number(page_text)
    if live_section != 0:
        for index, line in enumerate(page_text):
            print(f"[{str(index)}] {line}")
        keep_lines_input = input("\nEnter lines to keep, separated by commas (no spaces): ")
        line_numbers_to_keep = keep_lines_input.split(",")
        lines_to_keep = []
        if keep_lines_input != "" and len(line_numbers_to_keep) > 0:
            for line_number in line_numbers_to_keep:
                lines_to_keep.append(page_text[int(line_number)])
            print(f"Keeping lines {line_numbers_to_keep}")
        else:
            print("Not keeping any lines.")

        new_section_final = new_section + "\n\n" + "\n".join(lines_to_keep)
        modify_page(fandom_client, page_to_edit, new_section_final, live_section)


