import os
import sys

# Basic node for doubly linked list
class DNode:
    def __init__(self, data=None):
        self.data = data
        self.prev = None
        self.next = None


# Doubly Linked List
class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def append(self, data):
        node = DNode(data)
        if self.is_empty():
            self.head = self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
        self._size += 1
        return node

    def prepend(self, data):
        node = DNode(data)
        if self.is_empty():
            self.head = self.tail = node
        else:
            self.head.prev = node
            node.next = self.head
            self.head = node
        self._size += 1
        return node

    def insert_at(self, index, data):
        if index < 0 or index > self._size:
            raise IndexError('Index out of bounds')
        if index == self._size:
            return self.append(data)
        if index == 0:
            return self.prepend(data)
        cur = self.head
        for _ in range(index):
            cur = cur.next
        node = DNode(data)
        prev = cur.prev
        prev.next = node
        node.prev = prev
        node.next = cur
        cur.prev = node
        self._size += 1
        return node

    def remove_node(self, node):
        if node is None:
            return
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = node.next = None
        data = node.data
        node.data = None
        self._size -= 1
        return data

    def pop_at(self, index):
        if index < 0 or index >= self._size:
            raise IndexError('Index out of bounds')
        cur = self.head
        for _ in range(index):
            cur = cur.next
        return self.remove_node(cur)

    def get_at(self, index):
        if index < 0 or index >= self._size:
            raise IndexError('Index out of bounds')
        cur = self.head
        for _ in range(index):
            cur = cur.next
        return cur.data

    def set_at(self, index, data):
        if index < 0 or index >= self._size:
            raise IndexError('Index out of bounds')
        cur = self.head
        for _ in range(index):
            cur = cur.next
        cur.data = data

    def find(self, predicate):
        # returns list of indices matching predicate
        res = []
        idx = 0
        cur = self.head
        while cur:
            if predicate(cur.data):
                res.append(idx)
            cur = cur.next
            idx += 1
        return res

    def iterate(self):
        cur = self.head
        while cur:
            yield cur.data
            cur = cur.next

    def clear(self):
        cur = self.head
        while cur:
            nxt = cur.next
            cur.prev = cur.next = None
            cur.data = None
            cur = nxt
        self.head = self.tail = None
        self._size = 0

# -------------------------
# Stack implemented using singly linked nodes
# -------------------------
class SNode:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self._size = 0

    def is_empty(self):
        return self.top is None

    def push(self, data):
        node = SNode(data)
        node.next = self.top
        self.top = node
        self._size += 1

    def pop(self):
        if self.is_empty():
            return None
        node = self.top
        self.top = node.next
        node.next = None
        self._size -= 1
        return node.data

    def peek(self):
        return None if self.is_empty() else self.top.data

    def size(self):
        return self._size

    def clear(self):
        self.top = None
        self._size = 0

# -------------------------
# Deque using DoublyLinkedList
# -------------------------
class Deque:
    def __init__(self):
        self._dll = DoublyLinkedList()

    def is_empty(self):
        return self._dll.is_empty()

    def append_right(self, data):
        return self._dll.append(data)

    def append_left(self, data):
        return self._dll.prepend(data)

    def pop_right(self):
        if self._dll.is_empty():
            return None
        return self._dll.pop_at(self._dll.size() - 1)

    def pop_left(self):
        if self._dll.is_empty():
            return None
        return self._dll.pop_at(0)

    def peek_right(self):
        if self._dll.is_empty():
            return None
        return self._dll.get_at(self._dll.size() - 1)

    def peek_left(self):
        if self._dll.is_empty():
            return None
        return self._dll.get_at(0)

    def iterate(self):
        return self._dll.iterate()

    def clear(self):
        self._dll.clear()

# -------------------------
# Pin array (simple fixed-size container using Python list for O(1) indexing)
# -------------------------
class PinArray:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self._arr = [None] * capacity

    def pin(self, index, item):
        if index < 0 or index >= self.capacity:
            raise IndexError('Pin index out of range')
        self._arr[index] = item

    def unpin(self, index):
        if index < 0 or index >= self.capacity:
            raise IndexError('Pin index out of range')
        self._arr[index] = None

    def get(self, index):
        if index < 0 or index >= self.capacity:
            raise IndexError('Pin index out of range')
        return self._arr[index]

    def list_pins(self):
        res = []
        for i in range(self.capacity):
            if self._arr[i] is not None:
                res.append((i, self._arr[i]))
        return res

# -------------------------
# File representation
# Each file stores its content as a DoublyLinkedList of lines
# -------------------------
class TextFile:
    def __init__(self, filename):
        self.filename = filename
        self.lines = DoublyLinkedList()
        self.is_dirty = False

    def load_from_disk(self):
        if not os.path.exists(self.filename):
            # new empty file
            return
        with open(self.filename, 'r', encoding='utf-8') as f:
            for line in f:
                self.lines.append(line.rstrip(''))
        self.is_dirty = False

    def save_to_disk(self):
        with open(self.filename, 'w', encoding='utf-8') as f:
            for line in self.lines.iterate():
                f.write(line + '')
        self.is_dirty = False

    def insert_line(self, index, text):
        if index < 0 or index > self.lines.size():
            raise IndexError('Line index out of range')
        self.lines.insert_at(index, text)
        self.is_dirty = True

    def delete_line(self, index):
        text = self.lines.pop_at(index)
        self.is_dirty = True
        return text

    def replace_line(self, index, text):
        old = self.lines.get_at(index)
        self.lines.set_at(index, text)
        self.is_dirty = True
        return old

    def get_line(self, index):
        return self.lines.get_at(index)

    def num_lines(self):
        return self.lines.size()

    def find_text(self, substring):
        res = []
        idx = 0
        for line in self.lines.iterate():
            if substring in line:
                res.append((idx, line))
            idx += 1
        return res

# -------------------------
# File Manager: manages multiple TextFile objects using DoublyLinkedList
# -------------------------
class FileManager:
    def __init__(self):
        self.files = DoublyLinkedList()  # nodes store TextFile objects
        self.current_index = -1  # index of current file

    def create_file(self, filename):
        tf = TextFile(filename)
        tf.is_dirty = True
        self.files.append(tf)
        self.current_index = self.files.size() - 1
        return tf

    def open_existing(self, filename):
        # if already opened, switch to it
        idx = 0
        cur = self.files.head
        while cur:
            if cur.data.filename == filename:
                self.current_index = idx
                return cur.data
            cur = cur.next
            idx += 1
        # not opened: create and load
        tf = TextFile(filename)
        tf.load_from_disk()
        self.files.append(tf)
        self.current_index = self.files.size() - 1
        return tf

    def close_current(self):
        if self.current_index < 0:
            return
        self.files.pop_at(self.current_index)
        if self.files.size() == 0:
            self.current_index = -1
        else:
            self.current_index = min(self.current_index, self.files.size() - 1)

    def get_current(self):
        if self.current_index < 0:
            return None
        return self.files.get_at(self.current_index)

    def list_files(self):
        res = []
        idx = 0
        for f in self.files.iterate():
            res.append((idx, f.filename, f.num_lines(), f.is_dirty))
            idx += 1
        return res

    def switch_to(self, index):
        if index < 0 or index >= self.files.size():
            raise IndexError('File index out of range')
        self.current_index = index

    def find_in_files(self, substring):
        res = []
        fidx = 0
        for f in self.files.iterate():
            found = f.find_text(substring)
            for (li, text) in found:
                res.append((fidx, f.filename, li, text))
            fidx += 1
        return res

    def find_file_index_by_name(self, filename):
        idx = 0
        cur = self.files.head
        while cur:
            if cur.data.filename == filename:
                return idx
            cur = cur.next
            idx += 1
        return -1

# -------------------------
# Editor combines FileManager, Clipboard, Undo/Redo stacks, PinArray
# -------------------------
class Editor:
    def __init__(self):
        self.fm = FileManager()
        self.clipboard = Deque()
        self.undo_stack = Stack()
        self.redo_stack = Stack()
        self.pins = PinArray(capacity=8)

    # file operations
    def new_file(self, filename):
        return self.fm.create_file(filename)

    def open_file(self, filename):
        return self.fm.open_existing(filename)

    def save_current(self):
        f = self.fm.get_current()
        if f is None:
            print('No file open')
            return
        f.save_to_disk()
        print(f'Saved {f.filename}')

    def save_all(self):
        idx = 0
        cur = self.fm.files.head
        while cur:
            cur.data.save_to_disk()
            cur = cur.next
            idx += 1
        print('All files saved')

    # editing
    def insert_line(self, index, text):
        f = self.fm.get_current()
        if f is None:
            raise RuntimeError('No file open')
        f.insert_line(index, text)
        op = {
            'type': 'insert',
            'filename': f.filename,
            'file_index': self.fm.current_index,
            'line_index': index,
            'text': text,
        }
        self.undo_stack.push(op)
        self.redo_stack.clear()

    def delete_line(self, index):
        f = self.fm.get_current()
        if f is None:
            raise RuntimeError('No file open')
        old = f.delete_line(index)
        op = {
            'type': 'delete',
            'filename': f.filename,
            'file_index': self.fm.current_index,
            'line_index': index,
            'text': old,
        }
        self.undo_stack.push(op)
        self.redo_stack.clear()

    def replace_line(self, index, text):
        f = self.fm.get_current()
        if f is None:
            raise RuntimeError('No file open')
        old = f.replace_line(index, text)
        op = {
            'type': 'replace',
            'filename': f.filename,
            'file_index': self.fm.current_index,
            'line_index': index,
            'old': old,
            'new': text,
        }
        self.undo_stack.push(op)
        self.redo_stack.clear()

    # clipboard operations (copy selected line(s) to clipboard)
    def copy_lines(self, start, end=None):
        f = self.fm.get_current()
        if f is None:
            raise RuntimeError('No file open')
        if end is None:
            end = start
        if start < 0 or end >= f.num_lines() or start > end:
            raise IndexError('Line range out of bounds')
        # clear previous clipboard and copy
        self.clipboard.clear()
        for idx in range(start, end + 1):
            ln = f.get_line(idx)
            self.clipboard.append_right(ln)

    def paste_at(self, index):
        f = self.fm.get_current()
        if f is None:
            raise RuntimeError('No file open')
        # snapshot clipboard
        items = [it for it in self.clipboard.iterate()]
        if not items:
            return
        for i, it in enumerate(items):
            f.insert_line(index + i, it)
        op = {
            'type': 'paste',
            'filename': f.filename,
            'file_index': self.fm.current_index,
            'line_index': index,
            'items': items,
            'count': len(items),
        }
        self.undo_stack.push(op)
        self.redo_stack.clear()

    def clear_clipboard(self):
        self.clipboard.clear()

    # internal: locate file by filename or stored index
    def _locate_file_for_op(self, op):
        # try filename first
        fname = op.get('filename')
        if fname:
            idx = self.fm.find_file_index_by_name(fname)
            if idx != -1:
                return idx
        # fallback to stored file_index
        fi = op.get('file_index')
        if fi is not None and 0 <= fi < self.fm.files.size():
            return fi
        return None

    # undo / redo
    def undo(self):
        op = self.undo_stack.pop()
        if op is None:
            print('Nothing to undo')
            return
        self._apply_undo(op)
        self.redo_stack.push(op)

    def redo(self):
        op = self.redo_stack.pop()
        if op is None:
            print('Nothing to redo')
            return
        self._apply_redo(op)
        self.undo_stack.push(op)

    def _apply_undo(self, op):
        fi = self._locate_file_for_op(op)
        if fi is None:
            print('File for undo not found')
            return
        try:
            self.fm.switch_to(fi)
        except Exception:
            print('Failed switching to file for undo')
            return
        f = self.fm.get_current()
        t = op['type']
        if t == 'insert':
            # remove the inserted line
            li = op['line_index']
            # guard
            if 0 <= li < f.num_lines():
                f.delete_line(li)
        elif t == 'delete':
            li = op['line_index']
            # re-insert the old text (if index too large, append)
            if li < 0:
                li = 0
            if li > f.num_lines():
                li = f.num_lines()
            f.insert_line(li, op['text'])
        elif t == 'replace':
            li = op['line_index']
            if 0 <= li < f.num_lines():
                f.replace_line(li, op['old'])
        elif t == 'paste':
            li = op['line_index']
            # remove count lines starting at line_index
            for _ in range(op.get('count', 0)):
                if 0 <= li < f.num_lines():
                    f.delete_line(li)
        else:
            print('Unknown op to undo', t)

    def _apply_redo(self, op):
        fi = self._locate_file_for_op(op)
        if fi is None:
            print('File for redo not found')
            return
        try:
            self.fm.switch_to(fi)
        except Exception:
            print('Failed switching to file for redo')
            return
        f = self.fm.get_current()
        t = op['type']
        if t == 'insert':
            # re-insert stored text
            li = op['line_index']
            text = op.get('text', '')
            if li < 0:
                li = 0
            if li > f.num_lines():
                li = f.num_lines()
            f.insert_line(li, text)
        elif t == 'delete':
            li = op['line_index']
            if 0 <= li < f.num_lines():
                f.delete_line(li)
        elif t == 'replace':
            li = op['line_index']
            new = op.get('new')
            if new is not None and 0 <= li < f.num_lines():
                f.replace_line(li, new)
        elif t == 'paste':
            li = op['line_index']
            items = op.get('items', [])
            if items:
                for i, it in enumerate(items):
                    f.insert_line(li + i, it)
        else:
            print('Unknown op to redo', t)

    # pin operations
    def pin_current(self, slot_index):
        f = self.fm.get_current()
        if f is None:
            raise RuntimeError('No file open')
        self.pins.pin(slot_index, (self.fm.current_index, f.filename))

    def unpin(self, slot_index):
        self.pins.unpin(slot_index)

    def open_pin(self, slot_index):
        item = self.pins.get(slot_index)
        if item is None:
            raise RuntimeError('No pin at slot')
        file_index, filename = item
        idx = self.fm.find_file_index_by_name(filename)
        if idx != -1:
            self.fm.switch_to(idx)
            return
        if 0 <= file_index < self.fm.files.size():
            self.fm.switch_to(file_index)
            return
        raise RuntimeError('Pinned file not found')

    # helpers for UI
    def show_current(self, max_lines=200):
        f = self.fm.get_current()
        if f is None:
            print('[No file open]')
            return
        print(f'--- File: {f.filename} ({f.num_lines()} lines) ---')
        idx = 0
        for line in f.lines.iterate():
            print(f'{idx:4d}: {line}')
            idx += 1
            if idx >= max_lines:
                break

# -------------------------
# Terminal UI
# -------------------------

HELP_TEXT = '''
Commands:
  new <filename>             - create new file and open it
  open <filename>            - open existing file
  save                       - save current file
  saveall                    - save all files
  close                      - close current file
  list                       - list opened files
  switch <index>             - switch to file by index
  show                       - display current file
  insert <index> <text>      - insert a line at index (0-based)
  delete <index>             - delete line at index
  replace <index> <text>     - replace line at index
  copy <start> [end]         - copy lines to clipboard
  paste <index>              - paste clipboard at index
  clearclip                  - clear clipboard
  undo                       - undo last op
  redo                       - redo
  find <substring>           - search substring across files (supports spaces)
  pin <slot>                 - pin current file to slot (0-based)
  unpin <slot>               - unpin slot
  showpins                   - list pinned slots
  openpin <slot>             - open file pinned at slot
  help                       - show this help
  exit                       - exit program
'''


def run_terminal():
    editor = Editor()
    print('Simple Terminal Text Editor — DSP01 (fixed)')
    print('Type help for commands')
    while True:
        try:
            cmd = input('> ')
        except (EOFError, KeyboardInterrupt):
            print('Exiting...')
            break
        if not cmd:
            continue
        base = cmd.strip().split(' ', 1)[0].lower()
        args = ''
        if ' ' in cmd:
            args = cmd.strip().split(' ', 1)[1]
        try:
            if base == 'help':
                print(HELP_TEXT)
            elif base == 'new':
                if not args:
                    print('usage: new <filename>')
                    continue
                fn = args.strip()
                editor.new_file(fn)
                print('Created and opened', fn)
            elif base == 'open':
                if not args:
                    print('usage: open <filename>')
                    continue
                fn = args.strip()
                editor.open_file(fn)
                print('Opened', fn)
            elif base == 'save':
                editor.save_current()
            elif base == 'saveall':
                editor.save_all()
            elif base == 'close':
                editor.fm.close_current()
                print('Closed current file')
            elif base == 'list':
                for idx, name, lines, dirty in editor.fm.list_files():
                    curmark = '<' if idx == editor.fm.current_index else ' '
                    print(f'{idx:2d}{curmark} {name} ({lines} lines) dirty={dirty}')
            elif base == 'switch':
                if not args:
                    print('usage: switch <index>')
                    continue
                i = int(args.strip())
                editor.fm.switch_to(i)
                print('Switched to', i)
            elif base == 'show':
                editor.show_current()
            elif base == 'insert':
                if not args or ' ' not in args:
                    print('usage: insert <index> <text>')
                    continue
                idx_str, text = args.split(' ', 1)
                idx = int(idx_str)
                editor.insert_line(idx, text)
                print('Inserted')
            elif base == 'delete':
                if not args:
                    print('usage: delete <index>')
                    continue
                idx = int(args.strip())
                editor.delete_line(idx)
                print('Deleted')
            elif base == 'replace':
                if not args or ' ' not in args:
                    print('usage: replace <index> <text>')
                    continue
                idx_str, text = args.split(' ', 1)
                idx = int(idx_str)
                editor.replace_line(idx, text)
                print('Replaced')
            elif base == 'copy':
                if not args:
                    print('usage: copy <start> [end]')
                    continue
                parts = args.split()
                if len(parts) == 1:
                    s = int(parts[0]); editor.copy_lines(s)
                elif len(parts) == 2:
                    s = int(parts[0]); e = int(parts[1]); editor.copy_lines(s, e)
                else:
                    print('usage: copy <start> [end]')
                    continue
                print('Copied to clipboard')
            elif base == 'paste':
                if not args:
                    print('usage: paste <index>')
                    continue
                idx = int(args.strip())
                editor.paste_at(idx)
                print('Pasted')
            elif base == 'clearclip':
                editor.clear_clipboard()
                print('Clipboard cleared')
            elif base == 'undo':
                editor.undo()
            elif base == 'redo':
                editor.redo()
            elif base == 'find':
                if not args:
                    print('usage: find <substring>')
                    continue
                substr = args
                results = editor.fm.find_in_files(substr)
                if results:
                    for fi, fname, li, text in results:
                        print(f'File idx={fi} {fname} line {li}: {text}')
                else:
                    print('No matches')
            elif base == 'pin':
                if not args:
                    print('usage: pin <slot_index>')
                    continue
                s = int(args.strip())
                editor.pin_current(s)
                print('Pinned current file to slot', s)
            elif base == 'unpin':
                if not args:
                    print('usage: unpin <slot_index>')
                    continue
                s = int(args.strip())
                editor.unpin(s)
                print('Unpinned', s)
            elif base == 'showpins':
                for s, val in editor.pins.list_pins():
                    print(f'slot {s}: file_index={val[0]} filename={val[1]}')
            elif base == 'openpin':
                if not args:
                    print('usage: openpin <slot>')
                    continue
                s = int(args.strip())
                editor.open_pin(s)
                print('Opened pinned file')
            elif base == 'exit':
                print('Goodbye')
                break
            else:
                print('Unknown command. Type help for list of commands')
        except Exception as e:
            print('Error:', str(e))


if __name__ == '__main__':
    run_terminal()
