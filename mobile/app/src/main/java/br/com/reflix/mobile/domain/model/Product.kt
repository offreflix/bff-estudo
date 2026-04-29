package br.com.reflix.mobile.domain.model

data class Product(
    val id: Int,
    val name: String,
    val price: Double,
    val stock: Int,
    val category: String?,
)
