# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/Lib/sqlite3/test/transactions.py
import sys, os, unittest, sqlite3 as sqlite

def get_db_path():
    return 'sqlite_testdb'


class TransactionTests(unittest.TestCase):

    def setUp(self):
        try:
            os.remove(get_db_path())
        except OSError:
            pass

        self.con1 = sqlite.connect(get_db_path(), timeout=0.1)
        self.cur1 = self.con1.cursor()
        self.con2 = sqlite.connect(get_db_path(), timeout=0.1)
        self.cur2 = self.con2.cursor()
        return

    def tearDown(self):
        self.cur1.close()
        self.con1.close()
        self.cur2.close()
        self.con2.close()
        try:
            os.unlink(get_db_path())
        except OSError:
            pass

        return

    def CheckDMLdoesAutoCommitBefore(self):
        self.cur1.execute('create table test(i)')
        self.cur1.execute('insert into test(i) values (5)')
        self.cur1.execute('create table test2(j)')
        self.cur2.execute('select i from test')
        res = self.cur2.fetchall()
        self.assertEqual(len(res), 1)
        return

    def CheckInsertStartsTransaction(self):
        self.cur1.execute('create table test(i)')
        self.cur1.execute('insert into test(i) values (5)')
        self.cur2.execute('select i from test')
        res = self.cur2.fetchall()
        self.assertEqual(len(res), 0)
        return

    def CheckUpdateStartsTransaction(self):
        self.cur1.execute('create table test(i)')
        self.cur1.execute('insert into test(i) values (5)')
        self.con1.commit()
        self.cur1.execute('update test set i=6')
        self.cur2.execute('select i from test')
        res = self.cur2.fetchone()[0]
        self.assertEqual(res, 5)
        return

    def CheckDeleteStartsTransaction(self):
        self.cur1.execute('create table test(i)')
        self.cur1.execute('insert into test(i) values (5)')
        self.con1.commit()
        self.cur1.execute('delete from test')
        self.cur2.execute('select i from test')
        res = self.cur2.fetchall()
        self.assertEqual(len(res), 1)
        return

    def CheckReplaceStartsTransaction(self):
        self.cur1.execute('create table test(i)')
        self.cur1.execute('insert into test(i) values (5)')
        self.con1.commit()
        self.cur1.execute('replace into test(i) values (6)')
        self.cur2.execute('select i from test')
        res = self.cur2.fetchall()
        self.assertEqual(len(res), 1)
        self.assertEqual(res[0][0], 5)
        return

    def CheckToggleAutoCommit(self):
        self.cur1.execute('create table test(i)')
        self.cur1.execute('insert into test(i) values (5)')
        self.con1.isolation_level = None
        self.assertEqual(self.con1.isolation_level, None)
        self.cur2.execute('select i from test')
        res = self.cur2.fetchall()
        self.assertEqual(len(res), 1)
        self.con1.isolation_level = 'DEFERRED'
        self.assertEqual(self.con1.isolation_level, 'DEFERRED')
        self.cur1.execute('insert into test(i) values (5)')
        self.cur2.execute('select i from test')
        res = self.cur2.fetchall()
        self.assertEqual(len(res), 1)
        return

    def CheckRaiseTimeout(self):
        if sqlite.sqlite_version_info < (3, 2, 2):
            return
        self.cur1.execute('create table test(i)')
        self.cur1.execute('insert into test(i) values (5)')
        try:
            self.cur2.execute('insert into test(i) values (5)')
            self.fail('should have raised an OperationalError')
        except sqlite.OperationalError:
            pass
        except:
            self.fail('should have raised an OperationalError')

        return

    def CheckLocking(self):
        if sqlite.sqlite_version_info < (3, 2, 2):
            return
        self.cur1.execute('create table test(i)')
        self.cur1.execute('insert into test(i) values (5)')
        try:
            self.cur2.execute('insert into test(i) values (5)')
            self.fail('should have raised an OperationalError')
        except sqlite.OperationalError:
            pass
        except:
            self.fail('should have raised an OperationalError')

        self.con1.commit()
        return

    def CheckRollbackCursorConsistency(self):
        con = sqlite.connect(':memory:')
        cur = con.cursor()
        cur.execute('create table test(x)')
        cur.execute('insert into test(x) values (5)')
        cur.execute('select 1 union select 2 union select 3')
        con.rollback()
        try:
            cur.fetchall()
            self.fail('InterfaceError should have been raised')
        except sqlite.InterfaceError as e:
            pass
        except:
            self.fail('InterfaceError should have been raised')

        return


class SpecialCommandTests(unittest.TestCase):

    def setUp(self):
        self.con = sqlite.connect(':memory:')
        self.cur = self.con.cursor()
        return

    def CheckVacuum(self):
        self.cur.execute('create table test(i)')
        self.cur.execute('insert into test(i) values (5)')
        self.cur.execute('vacuum')
        return

    def CheckDropTable(self):
        self.cur.execute('create table test(i)')
        self.cur.execute('insert into test(i) values (5)')
        self.cur.execute('drop table test')
        return

    def CheckPragma(self):
        self.cur.execute('create table test(i)')
        self.cur.execute('insert into test(i) values (5)')
        self.cur.execute('pragma count_changes=1')
        return

    def tearDown(self):
        self.cur.close()
        self.con.close()
        return


def suite():
    default_suite = unittest.makeSuite(TransactionTests, 'Check')
    special_command_suite = unittest.makeSuite(SpecialCommandTests, 'Check')
    return unittest.TestSuite((default_suite, special_command_suite))


def test():
    runner = unittest.TextTestRunner()
    runner.run(suite())
    return


if __name__ == '__main__':
    test()
