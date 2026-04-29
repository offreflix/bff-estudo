package br.com.reflix.mobile.domain.repository

import br.com.reflix.mobile.domain.model.Product

interface CatalogRepository {
    suspend fun getCatalog(): List<Product>
    suspend fun searchCatalog(query: String): List<Product>
}
