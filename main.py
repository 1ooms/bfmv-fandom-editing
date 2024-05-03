from mwcleric.fandom_client import FandomClient
from mwcleric.auth_credentials import AuthCredentials
from mwcleric.wiki_client import WikiClient

from mwclient import Site
from mwclient import page

import page_editor
from page_editor import page_editor_main


def get_pages():
    with open("page_names.json") as f:
        pages = f.read().splitlines()
    page_dict = {}
    for page in pages:
        page_split = page.split(" | ", 1)
        page_name = page_split[0]
        if len(page_split) == 2:
            page_id = page_split[1]
        else:
            page_id = ""
        page_dict[page_name] = page_id
    return page_dict


def save_pages(new_pages):
    with open("page_names.json", "w") as f:
        for key, value in new_pages.items():
            f.write(f"{key} | {value}\n")


def save_page_names(site):
    category = site.categories["Songs by Bullet For My Valentine"]
    pages = get_pages()
    new_pages = {}
    new_page_names = 0
    for page in category:
        if page.name not in pages.keys():
            new_pages[page.name] = ""
            new_page_names += 1
        elif page.name in pages.keys():
            new_pages[page.name] = pages.get(page.name)
    save_pages(new_pages)
    print(f"Added {new_page_names} page names to the list.")
    print(f"There are now {len(new_pages)} page names in the list.")
    return new_pages


def save_page_ids():
    pages = get_pages()
    for page in pages:
        page_id = input(
            f"Edit song id for: {page}\n"
            f"The current id is: {pages[page]}\n"
            f"Enter new id or press enter to skip: ")
        if page_id == "":
            pass
        else:
            pages[page] = page_id
    save_pages(pages)
    return pages


def main():
    credentials = AuthCredentials(user_file="pine")
    url = "bfmv.fandom.com/"
    site = Site(host=url, path="")
    fandom_client = FandomClient(wiki="bfmv", credentials=credentials)

    page_name = "TestPage"
    # new_section = "this line was edited by a bot."
    with open("live_section_base.txt", "r") as f:
        new_section = f.read()

    page_editor.page_editor_main(
        fandom_client=fandom_client,
        site=site,
        page_name=page_name,
        new_section=new_section
    )

    # pages = save_page_names(site)
    # print(pages)
    #
    # pages = save_page_ids()
    # print(pages)


if __name__ == '__main__':
    main()
