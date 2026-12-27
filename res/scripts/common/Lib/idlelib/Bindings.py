# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/Lib/idlelib/Bindings.py
from idlelib.configHandler import idleConf
menudefs = [
 (
  'file',
  [
   97, 
   98, 
   99, 
   100, 
   101, 
   96, 
   102, 
   103, 
   104, 
   96, 
   105, 
   96, 
   106, 
   107]),
 (
  'edit',
  [
   108, 
   109, 
   96, 
   110, 
   111, 
   112, 
   113, 
   96, 
   114, 
   115, 
   116, 
   117, 
   118, 
   119]),
 (
  'format',
  [
   120, 
   121, 
   122, 
   123, 
   124, 
   125, 
   126, 
   127]),
 (
  'run',
  [
   ('Python Shell', '<<open-python-shell>>')]),
 (
  'shell',
  [
   ('_View Last Restart', '<<view-restart>>'),
   ('_Restart Shell', '<<restart-shell>>'),
   None,
   ('_Interrupt Execution', '<<interrupt-execution>>')]),
 (
  'debug',
  [
   ('_Go to File/Line', '<<goto-file-line>>'),
   ('!_Debugger', '<<toggle-debugger>>'),
   ('_Stack Viewer', '<<open-stack-viewer>>'),
   ('!_Auto-open Stack Viewer', '<<toggle-jit-stack-viewer>>')]),
 (
  'options',
  [
   ('Configure _IDLE', '<<open-config-dialog>>'),
   None]),
 (
  'help',
  [
   ('_About IDLE', '<<about-idle>>'),
   None,
   ('_IDLE Help', '<<help>>'),
   ('Python _Docs', '<<python-docs>>')])]
default_keydefs = idleConf.GetCurrentKeySet()
