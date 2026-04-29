package br.com.reflix.mobile.presentation.catalog

import br.com.reflix.mobile.domain.model.Product

sealed interface CatalogUiState {
    data object Loading : CatalogUiState
    data class Success(val products: List<Product>) : CatalogUiState
    data class Error(val message: String) : CatalogUiState
}
