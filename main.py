from json import load, dump
from mwcleric.fandom_client import FandomClient
from mwcleric.auth_credentials import AuthCredentials
from mwclient import Site

from page_editor import page_editor_main


def get_pages():
    with open("page_names.json") as f:
        pages = load(f)
    return pages


def save_pages(new_pages):
    with open("page_names.json", "w") as f:
        dump(new_pages, f, indent=4)


def save_page_names(site):
    category = site.categories["Songs by Bullet For My Valentine"]
    pages = get_pages()
    new_pages = {}
    number_of_new_pages = 0
    for page in category:
        if page.name not in pages.keys():
            new_pages[page.name] = ""
            number_of_new_pages += 1
        elif page.name in pages.keys():
            new_pages[page.name] = pages.get(page.name)
    save_pages(new_pages)
    print(f"Added {number_of_new_pages} page names to the list.")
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

    # page_editor_main(
    #     fandom_client=fandom_client,
    #     site=site,
    #     page_name=page_name,
    #     new_section=new_section
    # )

    pages = save_page_names(site)
    print(pages)

    pages = save_page_ids()
    print(pages)


if __name__ == '__main__':
    main()
