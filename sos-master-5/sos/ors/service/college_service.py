from ..dao.college_dao import CollegeDao
from ..service.base_service import BaseService


class CollegeService(BaseService):

    def get_dao(self):
        return CollegeDao()

