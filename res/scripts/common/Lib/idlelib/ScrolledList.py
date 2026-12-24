# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/Lib/idlelib/ScrolledList.py
from Tkinter import *
from idlelib import macosxSupport

class ScrolledList:
    default = '(None)'

    def __init__(self, master, **options):
        self.master = master
        self.frame = frame = Frame(master)
        self.frame.pack(fill='both', expand=1)
        self.vbar = vbar = Scrollbar(frame, name='vbar')
        self.vbar.pack(side='right', fill='y')
        self.listbox = listbox = Listbox(frame, exportselection=0, background='white')
        if options:
            listbox.configure(options)
        listbox.pack(expand=1, fill='both')
        vbar['command'] = listbox.yview
        listbox['yscrollcommand'] = vbar.set
        listbox.bind('<ButtonRelease-1>', self.click_event)
        listbox.bind('<Double-ButtonRelease-1>', self.double_click_event)
        if macosxSupport.isAquaTk():
            listbox.bind('<ButtonPress-2>', self.popup_event)
            listbox.bind('<Control-Button-1>', self.popup_event)
        else:
            listbox.bind('<ButtonPress-3>', self.popup_event)
        listbox.bind('<Key-Up>', self.up_event)
        listbox.bind('<Key-Down>', self.down_event)
        self.clear()
        return

    def close(self):
        self.frame.destroy()
        return

    def clear(self):
        self.listbox.delete(0, 'end')
        self.empty = 1
        self.listbox.insert('end', self.default)
        return

    def append(self, item):
        if self.empty:
            self.listbox.delete(0, 'end')
            self.empty = 0
        self.listbox.insert('end', str(item))
        return

    def get(self, index):
        return self.listbox.get(index)

    def click_event(self, event):
        self.listbox.activate('@%d,%d' % (event.x, event.y))
        index = self.listbox.index('active')
        self.select(index)
        self.on_select(index)
        return 'break'

    def double_click_event(self, event):
        index = self.listbox.index('active')
        self.select(index)
        self.on_double(index)
        return 'break'

    menu = None

    def popup_event(self, event):
        if not self.menu:
            self.make_menu()
        menu = self.menu
        self.listbox.activate('@%d,%d' % (event.x, event.y))
        index = self.listbox.index('active')
        self.select(index)
        menu.tk_popup(event.x_root, event.y_root)
        return

    def make_menu(self):
        menu = Menu(self.listbox, tearoff=0)
        self.menu = menu
        self.fill_menu()
        return

    def up_event(self, event):
        index = self.listbox.index('active')
        if self.listbox.selection_includes(index):
            index = index - 1
        else:
            index = self.listbox.size() - 1
        if index < 0:
            self.listbox.bell()
        else:
            self.select(index)
            self.on_select(index)
        return 'break'

    def down_event(self, event):
        index = self.listbox.index('active')
        if self.listbox.selection_includes(index):
            index = index + 1
        else:
            index = 0
        if index >= self.listbox.size():
            self.listbox.bell()
        else:
            self.select(index)
            self.on_select(index)
        return 'break'

    def select(self, index):
        self.listbox.focus_set()
        self.listbox.activate(index)
        self.listbox.selection_clear(0, 'end')
        self.listbox.selection_set(index)
        self.listbox.see(index)
        return

    def fill_menu(self):
        return

    def on_select(self, index):
        return

    def on_double(self, index):
        return


def _scrolled_list(parent):
    root = Tk()
    root.title('Test ScrolledList')
    width, height, x, y = list(map(int, re.split('[x+]', parent.geometry())))
    root.geometry('+%d+%d' % (x, y + 150))

    class MyScrolledList(ScrolledList):

        def fill_menu(self):
            self.menu.add_command(label='right click')
            return

        def on_select(self, index):
            print 'select', self.get(index)
            return

        def on_double(self, index):
            print 'double', self.get(index)
            return

    scrolled_list = MyScrolledList(root)
    for i in range(30):
        scrolled_list.append('Item %02d' % i)

    root.mainloop()
    return


if __name__ == '__main__':
    from idlelib.idle_test.htest import run
    run(_scrolled_list)
