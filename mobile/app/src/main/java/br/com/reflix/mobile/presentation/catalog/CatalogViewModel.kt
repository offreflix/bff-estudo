package br.com.reflix.mobile.presentation.catalog

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import br.com.reflix.mobile.domain.usecase.GetCatalogUseCase
import br.com.reflix.mobile.domain.usecase.SearchCatalogUseCase
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.FlowPreview
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.debounce
import kotlinx.coroutines.flow.distinctUntilChanged
import kotlinx.coroutines.flow.launchIn
import kotlinx.coroutines.flow.onEach
import kotlinx.coroutines.launch
import javax.inject.Inject

@OptIn(FlowPreview::class)
@HiltViewModel
class CatalogViewModel @Inject constructor(
    private val getCatalog: GetCatalogUseCase,
    private val searchCatalog: SearchCatalogUseCase,
) : ViewModel() {

    private val _uiState = MutableStateFlow<CatalogUiState>(CatalogUiState.Loading)
    val uiState: StateFlow<CatalogUiState> = _uiState

    val query = MutableStateFlow("")

    init {
        query
            .debounce(300)
            .distinctUntilChanged()
            .onEach { q -> if (q.isBlank()) loadAll() else search(q) }
            .launchIn(viewModelScope)
        loadAll()
    }

    fun loadAll() {
        viewModelScope.launch {
            _uiState.value = CatalogUiState.Loading
            runCatching { getCatalog() }
                .onSuccess { _uiState.value = CatalogUiState.Success(it) }
                .onFailure { e -> _uiState.value = CatalogUiState.Error(e.message ?: "Erro desconhecido") }
        }
    }

    private fun search(q: String) {
        viewModelScope.launch {
            _uiState.value = CatalogUiState.Loading
            runCatching { searchCatalog(q) }
                .onSuccess { _uiState.value = CatalogUiState.Success(it) }
                .onFailure { e -> _uiState.value = CatalogUiState.Error(e.message ?: "Erro desconhecido") }
        }
    }
}
