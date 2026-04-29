package br.com.reflix.mobile.domain.usecase

import br.com.reflix.mobile.domain.model.DashboardData
import br.com.reflix.mobile.domain.repository.DashboardRepository
import javax.inject.Inject

class GetDashboardUseCase @Inject constructor(
    private val repository: DashboardRepository,
) {
    suspend operator fun invoke(userId: Int): DashboardData? = repository.getDashboard(userId)
}
