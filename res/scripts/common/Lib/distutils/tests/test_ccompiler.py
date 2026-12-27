# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/Lib/distutils/tests/test_ccompiler.py
import os, unittest
from test.test_support import captured_stdout
from distutils.ccompiler import gen_lib_options, CCompiler, get_default_compiler
from distutils.sysconfig import customize_compiler
from distutils import debug
from distutils.tests import support

class FakeCompiler(object):

    def library_dir_option(self, dir):
        return '-L' + dir

    def runtime_library_dir_option(self, dir):
        return [
         '-cool', '-R' + dir]

    def find_library_file(self, dirs, lib, debug=0):
        return 'found'

    def library_option(self, lib):
        return '-l' + lib


class CCompilerTestCase(support.EnvironGuard, unittest.TestCase):

    def test_set_executables(self):

        class MyCCompiler(CCompiler):
            executables = {'compiler': '', 'compiler_cxx': '', 'linker': ''}

        compiler = MyCCompiler()
        compiler.set_executables(compiler=['env', 'OMPI_MPICC=clang', 'mpicc'])
        self.assertEqual(compiler.compiler, ['env',
         'OMPI_MPICC=clang',
         'mpicc'])
        compiler.set_executables(compiler_cxx='env OMPI_MPICXX=clang++ mpicxx')
        self.assertEqual(compiler.compiler_cxx, ['env',
         'OMPI_MPICXX=clang++',
         'mpicxx'])
        compiler.set_executables(linker=u'env OMPI_MPICXX=clang++ mpiCC')
        self.assertEqual(compiler.linker, [u'env',
         u'OMPI_MPICXX=clang++',
         u'mpiCC'])
        return

    def test_gen_lib_options(self):
        compiler = FakeCompiler()
        libdirs = ['lib1', 'lib2']
        runlibdirs = ['runlib1']
        libs = [os.path.join('dir', 'name'), 'name2']
        opts = gen_lib_options(compiler, libdirs, runlibdirs, libs)
        wanted = [7, 8, 9, 10, 11, 
         12]
        self.assertEqual(opts, wanted)
        return

    def test_debug_print(self):

        class MyCCompiler(CCompiler):
            executables = {}

        compiler = MyCCompiler()
        with captured_stdout() as stdout:
            compiler.debug_print('xxx')
        stdout.seek(0)
        self.assertEqual(stdout.read(), '')
        debug.DEBUG = True
        try:
            with captured_stdout() as stdout:
                compiler.debug_print('xxx')
            stdout.seek(0)
            self.assertEqual(stdout.read(), 'xxx\n')
        finally:
            debug.DEBUG = False

        return

    @unittest.skipUnless(get_default_compiler() == 'unix', 'not testing if default compiler is not unix')
    def test_customize_compiler(self):
        os.environ['AR'] = 'my_ar'
        os.environ['ARFLAGS'] = '-arflags'

        class compiler:
            compiler_type = 'unix'

            def set_executables(self, **kw):
                self.exes = kw
                return

        comp = compiler()
        customize_compiler(comp)
        self.assertEqual(comp.exes['archiver'], 'my_ar -arflags')
        return


def test_suite():
    return unittest.makeSuite(CCompilerTestCase)


if __name__ == '__main__':
    unittest.main(defaultTest='test_suite')
