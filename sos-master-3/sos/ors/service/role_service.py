from ..dao.role_dao import RoleDao


class RoleService:

    def get_dao(self):
        return RoleDao()

    def save(self, obj):
        return self.get_dao().save(obj)


    def get(self,pk):
        return self.get_dao().get(pk)


    def delete(self,id):
        return self.get_dao().delete(id)


    def find_by_name(self,name):
        return self.get_dao().find_by_name(name)


    def search(self,params):
        return self.get_dao().search(params)