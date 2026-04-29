package br.com.reflix.mobile.domain.repository

import br.com.reflix.mobile.domain.model.User

interface ProfileRepository {
    suspend fun getProfile(userId: Int): User?
}
