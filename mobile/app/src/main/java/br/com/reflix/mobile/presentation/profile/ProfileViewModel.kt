package br.com.reflix.mobile.presentation.profile

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import br.com.reflix.mobile.domain.usecase.GetProfileUseCase
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.launch
import javax.inject.Inject

private const val USER_ID = 1

@HiltViewModel
class ProfileViewModel @Inject constructor(
    private val getProfile: GetProfileUseCase,
) : ViewModel() {

    private val _uiState = MutableStateFlow<ProfileUiState>(ProfileUiState.Loading)
    val uiState: StateFlow<ProfileUiState> = _uiState

    init {
        load()
    }

    fun load() {
        viewModelScope.launch {
            _uiState.value = ProfileUiState.Loading
            runCatching { getProfile(USER_ID) }
                .onSuccess { user ->
                    _uiState.value = if (user != null)
                        ProfileUiState.Success(user)
                    else
                        ProfileUiState.Error("Usuário não encontrado")
                }
                .onFailure { e ->
                    _uiState.value = ProfileUiState.Error(e.message ?: "Erro desconhecido")
                }
        }
    }
}
