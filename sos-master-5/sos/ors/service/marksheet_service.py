from ..dao.marksheet_dao import MarksheetDao
from ..service.base_service import BaseService


class MarksheetService(BaseService):

    def get_dao(self):
        return MarksheetDao()

