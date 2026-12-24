# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/common/components_presenter.py
from __future__ import absolute_import
import typing
from gui.impl.common.base_sub_model_view import BaseSubModelView
from gui.impl.pub import ViewImpl
if typing.TYPE_CHECKING:
    from frameworks.wulf import View, ViewEvent, Window

class ComponentsPresenterView(ViewImpl):

    def __init__(self, settings):
        self.__componentPresenters = []
        super(ComponentsPresenterView, self).__init__(settings)
        return

    def _onLoading(self, *args, **kwargs):
        super(ComponentsPresenterView, self)._onLoading(args, kwargs)
        self.__componentPresenters.extend(self._registerSubModels())
        for presenter in self.__componentPresenters:
            presenter.initialize()

        return

    def _finalize(self):
        for presenter in self.__componentPresenters:
            presenter.finalize()

        self.__componentPresenters = None
        super(ComponentsPresenterView, self)._finalize()
        return

    def createToolTipContent(self, event, contentID):
        for presenter in self.__componentPresenters:
            content = presenter.createToolTipContent(event, contentID)
            if content is not None:
                return content

        return super(ComponentsPresenterView, self).createToolTipContent(event, contentID)

    def createToolTip(self, event):
        for presenter in self.__componentPresenters:
            content = presenter.createToolTip(event)
            if content is not None:
                return content

        return super(ComponentsPresenterView, self).createToolTip(event)

    def createPopOverContent(self, event):
        for presenter in self.__componentPresenters:
            content = presenter.createPopOverContent(event)
            if content is not None:
                return content

        return super(ComponentsPresenterView, self).createPopOverContent(event)

    def _registerSubModels(self):
        raise NotImplementedError
        return


class BaseSubModelViewWithToolTips(BaseSubModelView):

    def createToolTipContent(self, event, contentID):
        return

    def createPopOverContent(self, event):
        return

    def createToolTip(self, event):
        return
