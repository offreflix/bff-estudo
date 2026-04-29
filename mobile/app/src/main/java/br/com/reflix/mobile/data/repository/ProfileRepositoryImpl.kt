package br.com.reflix.mobile.data.repository

import br.com.reflix.mobile.data.graphql.GetProfileQuery
import br.com.reflix.mobile.domain.model.User
import br.com.reflix.mobile.domain.repository.ProfileRepository
import com.apollographql.apollo.ApolloClient
import javax.inject.Inject

class ProfileRepositoryImpl @Inject constructor(
    private val apollo: ApolloClient,
) : ProfileRepository {

    override suspend fun getProfile(userId: Int): User? {
        val response = apollo.query(GetProfileQuery(userId = userId)).execute()
        val user = response.data?.profile ?: return null
        return User(
            id = user.id,
            name = user.name,
            avatar = user.avatar,
            preferences = user.preferences,
        )
    }
}
