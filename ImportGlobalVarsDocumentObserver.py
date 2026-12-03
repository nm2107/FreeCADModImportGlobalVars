import FreeCAD
from ImportGlobalVars import LinkResult, linkGlobalVarsToDocument


class ImportGlobalVarsDocumentObserver():
    newLinkCreated = False

    # As we need to have the document path on disk, the observer watches on save finish event,
    # and triggers a new save to store the link only when it is newly created.
    def slotFinishSaveDocument(self, document: FreeCAD.Document, docName: str) -> None:
        # prevent infinite loop
        if (self.newLinkCreated):
            self.newLinkCreated = False

            return

        res = linkGlobalVarsToDocument(document)
        if (LinkResult.LINK_CREATED == res):
            self.newLinkCreated = True
            # need to save again the document to store the link
            document.save()

def registerObserver() -> None:
    observer = ImportGlobalVarsDocumentObserver()
    FreeCAD.addDocumentObserver(observer)
