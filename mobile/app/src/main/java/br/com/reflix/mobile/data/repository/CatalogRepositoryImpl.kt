package br.com.reflix.mobile.data.repository

import br.com.reflix.mobile.data.graphql.GetCatalogQuery
import br.com.reflix.mobile.data.graphql.SearchCatalogQuery
import br.com.reflix.mobile.domain.model.Product
import br.com.reflix.mobile.domain.repository.CatalogRepository
import com.apollographql.apollo.ApolloClient
import javax.inject.Inject

class CatalogRepositoryImpl @Inject constructor(
    private val apollo: ApolloClient,
) : CatalogRepository {

    override suspend fun getCatalog(): List<Product> {
        val response = apollo.query(GetCatalogQuery()).execute()
        return response.data?.catalog?.map { p ->
            Product(
                id = p.id,
                name = p.name,
                price = p.price,
                stock = p.stock,
                category = p.category,
            )
        } ?: emptyList()
    }

    override suspend fun searchCatalog(query: String): List<Product> {
        val response = apollo.query(SearchCatalogQuery(q = query)).execute()
        return response.data?.searchCatalog?.map { p ->
            Product(
                id = p.id,
                name = p.name,
                price = p.price,
                stock = p.stock,
                category = p.category,
            )
        } ?: emptyList()
    }
}
