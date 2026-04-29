package br.com.reflix.mobile.domain.usecase

import br.com.reflix.mobile.domain.model.User
import br.com.reflix.mobile.domain.repository.ProfileRepository
import javax.inject.Inject

class GetProfileUseCase @Inject constructor(
    private val repository: ProfileRepository,
) {
    suspend operator fun invoke(userId: Int): User? = repository.getProfile(userId)
}
