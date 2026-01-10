import allure


class TestGetOrderUser:
    @allure.feature('Получение заказов пользователя')
    @allure.story('Успешное получение заказов авторизованным пользователем')
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_order_user_authorized_success(self, user_token, delete_user, get_order_user):
        with allure.step("Получение заказов пользователя с токеном"):
            response = get_order_user.get_order_user(user_token)

        with allure.step("Проверка успешного получения заказов"):
            assert response.status_code == 200
            assert response.json()['success'] == True

        with allure.step("Удаление пользователя"):
            delete_user(user_token)

    @allure.feature('Получение заказов пользователя')
    @allure.story('Ошибка при получении заказов неавторизованным пользователем')
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_order_user_unauthorized_error(self, user_token, delete_user, get_order_user):
        with allure.step("Попытка получения заказов без авторизации"):
            response = get_order_user.get_order_user()

        with allure.step("Проверка ошибки авторизации"):
            assert response.status_code == 401
            assert response.json()['success'] == False

        with allure.step("Удаление пользователя"):
            delete_user(user_token)
