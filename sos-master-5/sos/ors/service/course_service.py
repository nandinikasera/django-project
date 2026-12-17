from ..dao.course_dao import CourseDao
from ..service.base_service import BaseService

class CourseService(BaseService):

    def get_dao(self):
        return CourseDao()