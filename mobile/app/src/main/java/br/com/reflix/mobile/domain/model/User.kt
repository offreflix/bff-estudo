package br.com.reflix.mobile.domain.model

data class User(
    val id: Int,
    val name: String,
    val avatar: String?,
    val preferences: List<String>,
)
