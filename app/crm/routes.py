from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from app.web.app import Application


def setup_routes(app: "Application"):
    from app.crm.view import AddUserView
    from app.crm.view import ListUsersView
    from app.crm.view import GetUserView

    app.router.add_view("/add_user", AddUserView)
    app.router.add_view("/list_users", ListUsersView)
    app.router.add_view("/get_user", GetUserView)
