from .start_menu import router as menu_router

def register_routers(dp):
    dp.include_router(menu_router)