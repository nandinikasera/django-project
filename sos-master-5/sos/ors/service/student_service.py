from ..dao.student_dao import StudentDao
from ..service.base_service import BaseService


class StudentService(BaseService):

    def get_dao(self):
        return StudentDao()

