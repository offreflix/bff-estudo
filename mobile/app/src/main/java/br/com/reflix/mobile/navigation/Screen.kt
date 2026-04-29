package br.com.reflix.mobile.navigation

sealed class Screen(val route: String, val label: String) {
    data object Dashboard : Screen("dashboard", "Home")
    data object Catalog : Screen("catalog", "Catálogo")
    data object Profile : Screen("profile", "Perfil")
}
