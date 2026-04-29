package br.com.reflix.mobile.domain.usecase

import br.com.reflix.mobile.domain.model.Product
import br.com.reflix.mobile.domain.repository.CatalogRepository
import javax.inject.Inject

class GetCatalogUseCase @Inject constructor(
    private val repository: CatalogRepository,
) {
    suspend operator fun invoke(): List<Product> = repository.getCatalog()
}
