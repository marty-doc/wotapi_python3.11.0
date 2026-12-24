# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/Lib/idlelib/idle_test/test_calltips.py
import unittest, idlelib.CallTips as ct
CTi = ct.CallTips()
import textwrap, types, warnings
default_tip = ''

class TC(object):
    tip = '(ai=None, *args)'

    def __init__(self, ai=None, *b):
        return

    __init__.tip = '(self, ai=None, *args)'

    def t1(self):
        return

    t1.tip = '(self)'

    def t2(self, ai, b=None):
        return

    t2.tip = '(self, ai, b=None)'

    def t3(self, ai, *args):
        return

    t3.tip = '(self, ai, *args)'

    def t4(self, *args):
        return

    t4.tip = '(self, *args)'

    def t5(self, ai, b=None, *args, **kw):
        return

    t5.tip = '(self, ai, b=None, *args, **kwargs)'

    def t6(no, self):
        return

    t6.tip = '(no, self)'

    def __call__(self, ci):
        return

    __call__.tip = '(self, ci)'

    @classmethod
    def cm(cls, a):
        return

    @staticmethod
    def sm(b):
        return


tc = TC()
signature = ct.get_arg_text

class Get_signatureTest(unittest.TestCase):

    def test_builtins(self):

        class List(list):
            pass

        class SB:
            __call__ = None

        def gtest(obj, out):
            self.assertEqual(signature(obj), out)
            return

        if List.__doc__ is not None:
            gtest(List, '()\n' + List.__doc__)
        gtest(list.__new__, 'T.__new__(S, ...) -> a new object with type S, a subtype of T')
        gtest(list.__init__, 'x.__init__(...) initializes x; see help(type(x)) for signature')
        append_doc = 'L.append(object) -- append object to end'
        gtest(list.append, append_doc)
        gtest([].append, append_doc)
        gtest(List.append, append_doc)
        gtest(types.MethodType, '()\ninstancemethod(function, instance, class)')
        gtest(SB(), default_tip)
        return

    def test_signature_wrap(self):
        if textwrap.TextWrapper.__doc__ is not None:
            self.assertEqual(signature(textwrap.TextWrapper), "(width=70, initial_indent='', subsequent_indent='', expand_tabs=True,\n    replace_whitespace=True, fix_sentence_endings=False, break_long_words=True,\n    drop_whitespace=True, break_on_hyphens=True)")
        return

    def test_docline_truncation(self):

        def f():
            return

        f.__doc__ = 'a' * 300
        self.assertEqual(signature(f), '()\n' + 'a' * (ct._MAX_COLS - 3) + '...')
        return

    def test_multiline_docstring(self):
        self.assertEqual(signature(list), "()\nlist() -> new empty list\nlist(iterable) -> new list initialized from iterable's items")

        def f():
            return

        s = 'a\nb\nc\nd\n'
        f.__doc__ = s + 300 * 'e' + 'f'
        self.assertEqual(signature(f), '()\n' + s + (ct._MAX_COLS - 3) * 'e' + '...')
        return

    def test_functions(self):

        def t1():
            return

        t1.tip = '()'

        def t2(a, b=None):
            return

        t2.tip = '(a, b=None)'

        def t3(a, *args):
            return

        t3.tip = '(a, *args)'

        def t4(*args):
            return

        t4.tip = '(*args)'

        def t5(a, b=None, *args, **kwds):
            return

        t5.tip = '(a, b=None, *args, **kwargs)'
        doc = '\ndoc' if t1.__doc__ is not None else ''
        for func in (t1, t2, t3, t4, t5, TC):
            self.assertEqual(signature(func), func.tip + doc)

        return

    def test_methods(self):
        doc = '\ndoc' if TC.__doc__ is not None else ''
        for meth in (TC.t1, TC.t2, TC.t3, TC.t4, TC.t5, TC.t6, TC.__call__):
            self.assertEqual(signature(meth), meth.tip + doc)

        self.assertEqual(signature(TC.cm), '(a)' + doc)
        self.assertEqual(signature(TC.sm), '(b)' + doc)
        return

    def test_bound_methods(self):
        doc = '\ndoc' if TC.__doc__ is not None else ''
        for meth, mtip in ((tc.t1, '()'), (tc.t4, '(*args)'), (tc.t6, '(self)'),
         (
          tc.__call__, '(ci)'), (tc, '(ci)'), (TC.cm, '(a)')):
            self.assertEqual(signature(meth), mtip + doc)

        return

    def test_starred_parameter(self):

        class C:

            def m1(*args):
                return

            def m2(**kwds):
                return

        def f1(args, kwargs, *a, **k):
            return

        def f2(args, kwargs, args1, kwargs1, *a, **k):
            return

        c = C()
        self.assertEqual(signature(C.m1), '(*args)')
        self.assertEqual(signature(c.m1), '(*args)')
        self.assertEqual(signature(C.m2), '(**kwargs)')
        self.assertEqual(signature(c.m2), '(**kwargs)')
        self.assertEqual(signature(f1), '(args, kwargs, *args1, **kwargs1)')
        self.assertEqual(signature(f2), '(args, kwargs, args1, kwargs1, *args2, **kwargs2)')
        return

    def test_no_docstring(self):

        def nd(s):
            return

        TC.nd = nd
        self.assertEqual(signature(nd), '(s)')
        self.assertEqual(signature(TC.nd), '(s)')
        self.assertEqual(signature(tc.nd), '()')
        return

    def test_attribute_exception(self):

        class NoCall(object):

            def __getattr__(self, name):
                raise BaseException
                return

        class Call(NoCall):

            def __call__(self, ci):
                return

        for meth, mtip in ((NoCall, '()'), (Call, '()'),
         (
          NoCall(), ''), (Call(), '(ci)')):
            self.assertEqual(signature(meth), mtip)

        return

    def test_non_callables(self):
        for obj in (0, 0.0, '0', '0', [], {}):
            self.assertEqual(signature(obj), '')

        return


class Get_entityTest(unittest.TestCase):

    def test_bad_entity(self):
        self.assertIsNone(CTi.get_entity('1//0'))
        return

    def test_good_entity(self):
        self.assertIs(CTi.get_entity('int'), int)
        return


class Py2Test(unittest.TestCase):

    def test_paramtuple_float(self):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            exec 'def f((a,b), c=0.0): pass'
        self.assertEqual(signature(f), '(<tuple>, c=0.0)')
        return


if __name__ == '__main__':
    unittest.main(verbosity=2, exit=False)
