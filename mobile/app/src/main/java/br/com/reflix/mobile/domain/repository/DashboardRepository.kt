package br.com.reflix.mobile.domain.repository

import br.com.reflix.mobile.domain.model.DashboardData

interface DashboardRepository {
    suspend fun getDashboard(userId: Int): DashboardData?
}
