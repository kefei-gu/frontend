"""Mock data for the hydroponic platform."""

MOCK_USERS = [
    {
        "id": 0,
        "username": "vben",
        "password": "123456",
        "realName": "Vben",
        "roles": ["super"],
    },
    {
        "id": 1,
        "username": "admin",
        "password": "123456",
        "realName": "Admin",
        "roles": ["admin"],
        "homePath": "/overview",
    },
    {
        "id": 2,
        "username": "jack",
        "password": "123456",
        "realName": "Jack",
        "roles": ["user"],
        "homePath": "/overview",
    },
]

MOCK_CODES = {
    "vben": ["AC_100100", "AC_100110", "AC_100120", "AC_100010"],
    "admin": ["AC_100010", "AC_100020", "AC_100030"],
    "jack": ["AC_1000001", "AC_1000002"],
}

DASHBOARD_MENUS = [
    {
        "meta": {"order": -1, "title": "page.dashboard.title"},
        "name": "Dashboard",
        "path": "/dashboard",
        "redirect": "/overview",
        "children": [
            {
                "name": "Overview",
                "path": "/overview",
                "component": "/dashboard/overview/index",
                "meta": {"affixTab": True, "title": "page.dashboard.overview"},
            },
            {
                "name": "GrowthSimulation",
                "path": "/simulation",
                "component": "/dashboard/simulation/index",
                "meta": {"title": "page.dashboard.simulation"},
            },
            {
                "name": "Comparison",
                "path": "/comparison",
                "component": "/dashboard/comparison/index",
                "meta": {"title": "page.dashboard.comparison"},
            },
            {
                "name": "History",
                "path": "/history",
                "component": "/dashboard/history/index",
                "meta": {"title": "page.dashboard.history"},
            },
        ],
    }
]
