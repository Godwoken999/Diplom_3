import allure
import requests

from urls import Urls


class UserMethods:

    @staticmethod
    @allure.step('Создать пользователя через API')
    def create_user(payload):
        return requests.post(Urls.CREATE_USER, json=payload)

    @staticmethod
    @allure.step('Удалить пользователя через API')
    def delete_user(headers):
        return requests.delete(Urls.DELETE_USER, headers=headers)