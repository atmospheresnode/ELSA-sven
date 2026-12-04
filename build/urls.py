# Stdlib imports

# Core Django imports
from django.urls import path, re_path, include

# Third-party app imports

# Imports from apps
from . import views



app_name='build'
urlpatterns = [
    # Alias
    re_path(r'^(?P<pk_bundle>\d+)/alias/$', views.alias, name='alias'),
    re_path(r'^(?P<pk_bundle>\d+)/alias_edit/(?P<pk_alias>[-\w]+)/$', views.alias_edit, name='alias_edit'),

    #re_path(r'^(?P<pk_bundle>\d+)/alias_delete/(?P<pk_alias>[-\w]+)/$', views.alias_delete, name='alias_delete'),

    # Alias_Delete
    re_path(r'^(?P<pk_bundle>\d+)/(?P<pk_alias>[-\w]+)/alias_delete/$', views.alias_delete, name='alias_delete'),

    #Citation Information Delete
    re_path(r'^(?P<pk_bundle>\d+)/(?P<pk_citation_information>[-\w]+)/citation_delete/$', views.delete_citation_information, name='citation_information_delete'),

    #Modification History Delete
    re_path(r'^(?P<pk_bundle>\d+)/(?P<pk_modification_history>[-\w]+)/modification_history/$', views.delete_modification_history, name='modification_history_delete'),

    # Build
    re_path(r'^$', views.build, name='build'),
    re_path(r'^(?P<bundle>\d+)/data_prep/$', views.data_prep, name='data_prep'),
    # Yes Intro Page (walkthrough enabled)
    re_path(r'^(?P<bundle_id>\d+)/walkthrough/yes_intro/$', views.yes_intro_page, name='yes_intro_page'),
    # The guided setup: every walkthrough step on one page, and its citation save.
    re_path(r'^(?P<pk_bundle>\d+)/setup/$', views.setup, name='setup'),
    re_path(r'^(?P<pk_bundle>\d+)/setup/citation/$', views.setup_citation, name='setup_citation'),
    re_path(r'^(?P<pk_bundle>\d+)/setup/discard/$', views.setup_discard, name='setup_discard'),
    # No Intro Page (walkthrough not enabled)
    re_path(r'^(?P<bundle_id>\d+)/walkthrough/no_intro/$', views.no_intro_page, name='no_intro_page'),



    # Bundle
    re_path(r'^(?P<pk_bundle>\d+)/$', views.bundle, name='bundle'), # Secure
    re_path(r'^(?P<pk_bundle>\d+)/confirm_delete/$', views.bundle_delete_new, name='bundle_delete'), # Secure
    re_path(r'^(?P<pk_bundle>\d+)/download/$', views.bundle_download, name='bundle_download'), # Need to secure.
    re_path(r'^success_delete/$', views.success_delete, name='bundle_delete'),

    # Citation_Information
    re_path(r'^(?P<pk_bundle>\d+)/citation_information/$', views.citation_information, name='citation_information'),
    
    #Edit Citation Information
    re_path(r'^(?P<pk_bundle>\d+)/citation_information_current/(?P<pk_citation_information>\d+)/$', views.edit_citation_information, name='edit_citation_information'),
    
    
    # Modification_History
    re_path(r'^(?P<pk_bundle>\d+)/modification_history/$', views.modification_history, name='modification_history'),

    # Context
    # re_path(r'^$', views.context, name='context'),        
    re_path(r'^(?P<pk_bundle>\d+)/context_search/$', views.context_search, name='context_search'),
    re_path(r'^(?P<pk_bundle>\d+)/contextsearch/investigation/$', views.context_search_investigation, name='context_search_investigation'),
    re_path(r'^(?P<pk_bundle>\d+)/contextsearch/investigation/(?P<pk_investigation>\d+)/instrument_host_or_facility/$', views.context_search_instrument_host_and_facility, name='context_search_instrument_host_and_facility'),
    re_path(r'^(?P<pk_bundle>\d+)/contextsearch/investigation/(?P<pk_investigation>\d+)/target/$', views.context_search_target_inv, name='context_search_target_investigation'),
    re_path(r'^(?P<pk_bundle>\d+)/contextsearch/investigation/(?P<pk_investigation>\d+)/instrument_host/(?P<pk_instrument_host>\d+)/instrument/$', views.context_search_instrument, name='context_search_instrument'),
    re_path(r'^(?P<pk_bundle>\d+)/contextsearch/facility/$', views.context_search_facility, name='context_search_facility'),
    re_path(r'^(?P<pk_bundle>\d+)/contextsearch/investigation/(?P<pk_investigation>\d+)/facility/(?P<pk_facility>\d+)/instrument/$', views.context_search_facility_instrument, name='context_search_facility_instrument'),
    re_path(r'^(?P<pk_bundle>\d+)/contextsearch/investigation/(?P<pk_investigation>\d+)/facility/(?P<pk_facility>\d+)/telescope/$', views.context_search_telescope, name='context_search_telescope'),
    re_path(r'^(?P<pk_bundle>\d+)/contextsearch/investigation/(?P<pk_investigation>\d+)/facility/(?P<pk_facility>\d+)/instrument_target/$', views.context_search_target_and_instrument, name='context_search_target_and_instrument'),
    re_path(r'^(?P<pk_bundle>\d+)/contextsearch/target/$', views.context_search_target, name='context_search_target'),

    re_path(r'^(?P<pk_bundle>\d+)/context/(?P<pk_target>\d+)/delete_target/$', views.delete_target, name='delete_target'),
    re_path(r'^(?P<pk_bundle>\d+)/context/(?P<pk_instrument>\d+)/delete_instrument/$', views.delete_instrument, name='delete_instrument'),
    re_path(r'^(?P<pk_bundle>\d+)/context/(?P<pk_instrument_host>\d+)/delete_instrument_host/$', views.delete_instrument_host, name='delete_instrument_host'),
    re_path(r'^(?P<pk_bundle>\d+)/context/(?P<pk_facility>\d+)/delete_facility/$', views.delete_facility, name='delete_facility'),
    re_path(r'^(?P<pk_bundle>\d+)/context/(?P<pk_investigation>\d+)/delete_investigation/$', views.delete_investigation, name='delete_investigation'),

    re_path(r'^investigations/$', views.investigations, name='investigations'),
    re_path(r'^instruments/$', views.instruments, name='instruments'),
    re_path(r'^instrument_hosts/$', views.instrument_hosts, name='instrument_hosts'),

    # Collections
    # re_path(r'^(?P<pk_bundle>\d+)/collections/$', views.collections, name='collections'),
    # re_path(r'^(?P<pk_bundle>\d+)/collections/$', views.collections, name='collections_document'),
    # re_path(r'^(?P<pk_bundle>\d+)/collections/$', views.collections, name='collections_additional'),
    re_path(r'^(?P<pk_bundle>\d+)/collection_document/$', views.collection_document, name='collection_document'),
    re_path(r'^(?P<pk_bundle>\d+)/collection_additional/$', views.collection_additional, name='collection_additional'),
    re_path(r'^(?P<pk_bundle>\d+)/annex_collection_document/$', views.annex_collection_document, name='annex_collection_document'),
    re_path(r'^(?P<pk_bundle>\d+)/collection/(?P<pk_collection>[-\w]+)/delete/$', views.delete_collection, name='delete_collection'),
    
    # Data
#    url(r'^(?P<pk_bundle>\d+)/data/$', views.data, name='data'),
    re_path(r'^(?P<pk_bundle>\d+)/data/(?P<pk_data>\d+)/$', views.data, name='data'),    
    re_path(r'^(?P<pk_bundle>\d+)/data/(?P<pk_product_observational>\d+)/$', views.product_observational, name='product_observational'),

    re_path(
        r'^(?P<pk_bundle>\d+)/data/(?P<pk_data>\d+)/product_observational/(?P<pk_product_observational>\d+)/array/$',
        views.array,
        name='array'
    ),


    re_path(r'^(?P<pk_bundle>\d+)/data/(?P<pk_data>\d+)/display_dictionary/(?P<pk_display_dictionary>\d+)/$', views.display_dictionary, name='display_dictionary'),




    re_path(r'^(?P<pk_bundle>\d+)/data/table/(?P<pk_product_observational>\d+)/$', views.table_detail, name='table_detail'),
    re_path(r'^(?P<pk_bundle>\d+)/(?P<pk_data>\d+)/table_creation/$', views.Table_Creation, name='table_creation'),
    re_path(r'^(?P<pk_bundle>\d+)/(?P<table>[-/w]+)/field_creation/$', views.Field_Creation, name='field_creation'),

    #Edit Table Field Information
    re_path(r'^(?P<pk_bundle>\d+)/table_field_information/(?P<pk_data>\d+)/(?P<pk_table>\d+)/$', views.edit_table_field_information, name='edit_table_field_information'),

    # Dictionary
    re_path(r'^(?P<pk_bundle>\d+)/data/array/display_dictionary/$', views.display_dictionary, name='display_dictionary'),
    
    # Document
    re_path(r'^(?P<pk_bundle>\d+)/document/$', views.document, name='document'),
    re_path(r'^(?P<pk_bundle>\d+)/document/product_document/(?P<pk_product_document>\d+)/$', views.product_document, name='product_document'),
    re_path(r'^(?P<pk_bundle>\d+)/document/annex_product_document/(?P<pk_product_document>\d+)/$', views.annex_product_document, name='annex_product_document'),

    re_path(r'^(?P<pk_bundle>\d+)/document/product_document/(?P<pk_product_document>\d+)/file/$', views.document_file, name='document_file'),
    #delete product document
    re_path(r'^(?P<pk_bundle>\d+)/document/product_document/(?P<pk_product_document>\d+)/delete/$', views.delete_product_document, name='delete_product_document'),    

    #delete net cdf file
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/bulk_delete/$', views.bulk_delete_netcdf, name='bulk_delete_netcdf'),

    # Disk-space check before a NetCDF upload, and the report a user can send when it fails
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/storage/check/$', views.netcdf_storage_check, name='netcdf_storage_check'),
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/storage/draft/$', views.netcdf_storage_draft, name='netcdf_storage_draft'),
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/storage/report/$', views.netcdf_storage_report, name='netcdf_storage_report'),
    # Resumable NetCDF uploads (tus). Each upload has its own URL; finish adds it to the bundle.
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/uploads/$', views.netcdf_upload_create, name='netcdf_upload_create'),
    path('<int:pk_bundle>/netcdf/uploads/check/', views.netcdf_upload_check, name='netcdf_upload_check'),
    path('<int:pk_bundle>/netcdf/uploads/<uuid:upload_id>/', views.netcdf_upload, name='netcdf_upload'),
    path('<int:pk_bundle>/netcdf/uploads/<uuid:upload_id>/finish/', views.netcdf_upload_finish,
         name='netcdf_upload_finish'),

    # One generated label's XML, fetched on demand by the Files tree
    re_path(r'^(?P<pk_bundle>\d+)/label_content/$', views.label_content, name='label_content'),
    # A collection's inventory table, shown in the same viewer (read-only; ?download=1 for the file)
    re_path(r'^(?P<pk_bundle>\d+)/inventory_content/$', views.inventory_content, name='inventory_content'),

    # AMA discipline metadata (the parts of the AMA area the NetCDF harvest cannot supply)
    re_path(r'^(?P<pk_bundle>\d+)/ama/collection/(?P<pk_collection>\d+)/$', views.ama_collection_defaults, name='ama_collection_defaults'),
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/(?P<pk_netcdf>\d+)/file/$', views.netcdf_file, name='netcdf_file'),
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/(?P<pk_netcdf>\d+)/inspect/$', views.netcdf_inspect, name='netcdf_inspect'),
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/(?P<pk_netcdf>\d+)/ama/$', views.netcdf_ama, name='netcdf_ama'),
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/(?P<pk_netcdf>\d+)/ama/reset/$', views.netcdf_ama_reset, name='netcdf_ama_reset'),
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/(?P<pk_netcdf>\d+)/ama/copy/$', views.netcdf_ama_copy, name='netcdf_ama_copy'),
    path('<int:pk_bundle>/netcdf/labels/', views.netcdf_label_refresh_status, name='netcdf_label_refresh_status'),
    path('<int:pk_bundle>/netcdf/labels/<int:pk_collection>/retry/', views.netcdf_label_refresh_retry,
         name='netcdf_label_refresh_retry'),
    re_path(r'^(?P<pk_bundle>\d+)/netcdf/(?P<pk_netcdf>\d+)/assign_collection/$', views.assign_netcdf_collection, name='assign_netcdf_collection'),
    
    # Submit Bundle for Review
    re_path(r'^(?P<pk_bundle>\d+)/submit/$', views.submit_bundle_internal, name='submit_bundle_internal'),

    # Changes ELSA made to old labels by itself
    re_path(r'^(?P<pk_bundle>\d+)/label-updates/seen/$', views.label_updates_seen, name='label_updates_seen'),

    # PDS validation. The bundle routes are used by the page, the report routes are staff-only.
    re_path(r'^(?P<pk_bundle>\d+)/validate/start/$', views.start_validation, name='start_validation'),
    re_path(r'^(?P<pk_bundle>\d+)/validate/status/$', views.validation_status, name='validation_status'),
    re_path(r'^(?P<pk_bundle>\d+)/validate/panel/$', views.validation_panel, name='validation_panel'),
    re_path(r'^validation/runs/$', views.validation_runs, name='validation_runs'),
    re_path(r'^validation/run/(?P<pk_run>\d+)/$', views.validation_report, name='validation_report'),

    # Beta Feedback
    re_path(r'^feedback/$', views.submit_feedback, name='submit_feedback'),
    
    # XML_Schema --> A view that no one sees.  So no xml_schema url.  This might even be removed 
    # completely from PDS4


]
