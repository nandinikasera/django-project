from ..models import User
from ..dao.user_dao import UserDao
from .base_service import BaseService


class UserService(BaseService):


    def get_dao(self):
        return UserDao()



    def authenticate(self,login_id,password):

        users=self.get_dao().find_by_unique_key('login_id',login_id)
        user=users.first()

        if user and user.password==password:
            return user


        return None




