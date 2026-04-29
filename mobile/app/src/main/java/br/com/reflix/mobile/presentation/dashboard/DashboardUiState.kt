package br.com.reflix.mobile.presentation.dashboard

import br.com.reflix.mobile.domain.model.DashboardData

sealed interface DashboardUiState {
    data object Loading : DashboardUiState
    data class Success(val data: DashboardData) : DashboardUiState
    data class Error(val message: String) : DashboardUiState
}
