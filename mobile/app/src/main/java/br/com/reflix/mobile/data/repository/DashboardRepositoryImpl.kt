package br.com.reflix.mobile.data.repository

import br.com.reflix.mobile.data.graphql.GetDashboardQuery
import br.com.reflix.mobile.domain.model.DashboardData
import br.com.reflix.mobile.domain.model.Product
import br.com.reflix.mobile.domain.model.User
import br.com.reflix.mobile.domain.repository.DashboardRepository
import com.apollographql.apollo.ApolloClient
import javax.inject.Inject

class DashboardRepositoryImpl @Inject constructor(
    private val apollo: ApolloClient,
) : DashboardRepository {

    override suspend fun getDashboard(userId: Int): DashboardData? {
        val response = apollo.query(GetDashboardQuery(userId = userId)).execute()
        val dashboard = response.data?.dashboard ?: return null
        return DashboardData(
            user = User(
                id = dashboard.user.id,
                name = dashboard.user.name,
                avatar = dashboard.user.avatar,
                preferences = dashboard.user.preferences,
            ),
            featuredProducts = dashboard.featuredProducts.map { p ->
                Product(
                    id = p.id,
                    name = p.name,
                    price = p.price,
                    stock = p.stock,
                    category = p.category,
                )
            },
            errors = dashboard.errors,
        )
    }
}
