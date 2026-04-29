package br.com.reflix.mobile.domain.model

data class DashboardData(
    val user: User,
    val featuredProducts: List<Product>,
    val errors: List<String>,
)
