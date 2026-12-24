# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/bwdebug.py
from __future__ import absolute_import, print_function
import BigWorld, sys
printPath = False

def getClassName(f):
    try:
        selfClass = f.f_locals['self'].__class__
        try:
            mro = selfClass.__mro__
        except AttributeError:
            stack = [
             selfClass]
            mro = []
            while stack:
                curr = stack.pop(0)
                mro.append(curr)
                stack += curr.__bases__

        funcName = f.f_code.co_name
        for c in mro:
            try:
                if funcName.startswith('__'):
                    method = c.__dict__['_' + c.__name__ + funcName]
                else:
                    method = c.__dict__[funcName]
                if method.func_code == f.f_code:
                    return c.__name__ + '.'
            except KeyError:
                pass

    except:
        pass

    return ''


def defaultOutputMethod(category, message, metaData):
    if category == '':
        print(message)
    else:
        print(('[{category}] {message}').format(category=category, message=message))
    return


def _printMessage(outputMethod, args, printPathArg):
    f = sys._getframe(2)
    output = ''
    if printPathArg:
        output += f.f_code.co_filename + '(' + str(f.f_lineno) + ') : '
    output += getClassName(f) + f.f_code.co_name + ': '
    output += (' ').join([str(m) for m in args])
    outputMethod('', output, '')
    return


def getOutputMethod(method):
    if not hasattr(BigWorld, method):
        return defaultOutputMethod
    return getattr(BigWorld, method)


def TRACE_MSG(*args):
    _printMessage(getOutputMethod('logTrace'), args, printPath)
    return


def DEBUG_MSG(*args):
    _printMessage(getOutputMethod('logDebug'), args, printPath)
    return


def INFO_MSG(*args):
    _printMessage(getOutputMethod('logInfo'), args, printPath)
    return


def NOTICE_MSG(*args):
    _printMessage(getOutputMethod('logNotice'), args, printPath)
    return


def WARNING_MSG(*args):
    _printMessage(getOutputMethod('logWarning'), args, True)
    return


def ERROR_MSG(*args):
    _printMessage(getOutputMethod('logError'), args, True)
    return


def CRITICAL_MSG(*args):
    _printMessage(getOutputMethod('logCritical'), args, True)
    return


def HACK_MSG(*args):
    _printMessage(getOutputMethod('logHack'), args, True)
    return


__all__ = [
 15, 
 16, 
 17, 
 18, 
 19, 
 20, 
 21, 
 22]
