from ..models import User
from ..dao.user_dao import UserDao


class UserService:


    def get_dao(self):
        return UserDao()

    def save(self,obj):
        return self.get_dao().save(obj)




    def get(self,pk):
        return self.get_dao().get(pk)




    def delete(self,id):
        return self.get_dao().delete(id)




    def find_by_login(self,login_id):
        return self.get_dao().find_by_login(login_id)


    def authenticate(self,login_id,password):

        query=User.objects.all()

        query=query.filter(login_id=login_id.strip())
        query = query.filter(password=password.strip())

        if len(query)>0:
            return query.first()
        else:
            return None


    def search(self,params):
        return self.get_dao().search(params)


