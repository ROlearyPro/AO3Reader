# This is a sample Python script.

# Press ⌃F5 to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.
import pathlib, ebooklib
from pathlib import Path, PosixPath, PurePosixPath
from ebooklib import epub
from bs4 import BeautifulSoup


class AO3Reader:
    def __init__(self, takein:PurePosixPath):
        self.takein = takein

    def extract(self):
        chapter = epub.read_epub(self)
        chapterlist = list(chapter.get_items_of_type(ebooklib.ITEM_DOCUMENT))
        output = chapterlist
        return output
        # Use a breakpoint in the code line below to debug your script.


    def chapter_stringify(chapter):
        # comment the main area out if it's not in green form.
        parseval = BeautifulSoup(chapter.get_body_content(), 'html.parser')
        parseval.text.replace('?>', '?\n').strip()
        parseval.text.replace('!>', '!\n').strip()
        parseval.text.replace('\">', '"\n').strip()
        parseval = parseval.text.replace('>', '.\n').strip()
        return parseval
    # Press the green button in the gutter to run the script.


if __name__ == '__main__':
    pathin = PosixPath.home()
    # first green form thing I saw there
    pathin =pathin.joinpath(PurePosixPath('downloads/Happiest_Place_on_Fur.epub'))
    print(pathin)
    val = AO3Reader.extract(pathin)
    print(val)
    # change list number for val based on which chapter you'd like to read, or iterate for all of them.
    readready = AO3Reader.chapter_stringify(val[2])
    print(readready)



# See PyCharm help at https://www.jetbrains.com/help/pycharm/
