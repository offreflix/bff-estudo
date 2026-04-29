package br.com.reflix.mobile.di

import br.com.reflix.mobile.data.repository.CatalogRepositoryImpl
import br.com.reflix.mobile.data.repository.DashboardRepositoryImpl
import br.com.reflix.mobile.data.repository.ProfileRepositoryImpl
import br.com.reflix.mobile.domain.repository.CatalogRepository
import br.com.reflix.mobile.domain.repository.DashboardRepository
import br.com.reflix.mobile.domain.repository.ProfileRepository
import dagger.Binds
import dagger.Module
import dagger.hilt.InstallIn
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
abstract class RepositoryModule {

    @Binds
    @Singleton
    abstract fun bindDashboardRepository(impl: DashboardRepositoryImpl): DashboardRepository

    @Binds
    @Singleton
    abstract fun bindCatalogRepository(impl: CatalogRepositoryImpl): CatalogRepository

    @Binds
    @Singleton
    abstract fun bindProfileRepository(impl: ProfileRepositoryImpl): ProfileRepository
}
