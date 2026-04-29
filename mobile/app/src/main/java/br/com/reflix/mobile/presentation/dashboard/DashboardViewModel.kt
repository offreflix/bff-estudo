package br.com.reflix.mobile.presentation.dashboard

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import br.com.reflix.mobile.domain.usecase.GetDashboardUseCase
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.launch
import javax.inject.Inject

private const val USER_ID = 1

@HiltViewModel
class DashboardViewModel @Inject constructor(
    private val getDashboard: GetDashboardUseCase,
) : ViewModel() {

    private val _uiState = MutableStateFlow<DashboardUiState>(DashboardUiState.Loading)
    val uiState: StateFlow<DashboardUiState> = _uiState

    init {
        load()
    }

    fun load() {
        viewModelScope.launch {
            _uiState.value = DashboardUiState.Loading
            runCatching { getDashboard(USER_ID) }
                .onSuccess { data ->
                    _uiState.value = if (data != null)
                        DashboardUiState.Success(data)
                    else
                        DashboardUiState.Error("Usuário não encontrado")
                }
                .onFailure { e ->
                    _uiState.value = DashboardUiState.Error(e.message ?: "Erro desconhecido")
                }
        }
    }
}
