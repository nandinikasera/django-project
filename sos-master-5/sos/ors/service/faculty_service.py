from ..dao.faculty_dao import FacultyDao
from ..service.base_service import BaseService

class FacultyService(BaseService):

    def get_dao(self):
        return FacultyDao()