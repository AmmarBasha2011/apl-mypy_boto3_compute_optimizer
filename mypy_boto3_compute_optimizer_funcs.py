"""مولّد تلقائياً — مكتبة mypy_boto3_compute_optimizer لـ APL.

مكتبة mypy_boto3_compute_optimizer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mypy_boto3_compute_optimizer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYPY_BOTO3_COMPUTE_OPTIMIZER_FUNCS = {
    "مكتبة_باجيناتور_جلب_ريكومينداتيون_بريفيرينسيس_باجيناتور": "mypy_boto3_compute_optimizer.paginator.GetRecommendationPreferencesPaginator",
    "مكتبة_باجيناتور_جلب_ريكومينداتيون_بريفيرينسيس_باجيناتور_باجينات": "mypy_boto3_compute_optimizer.paginator.GetRecommendationPreferencesPaginator.paginate",
    "مكتبة_باجيناتور_جلب_ريكومينداتيون_سوماريس_باجيناتور": "mypy_boto3_compute_optimizer.paginator.GetRecommendationSummariesPaginator",
    "مكتبة_باجيناتور_جلب_ريكومينداتيون_سوماريس_باجيناتور_باجينات": "mypy_boto3_compute_optimizer.paginator.GetRecommendationSummariesPaginator.paginate",
    "مكتبة_باجيناتور_جلب_لامبدا_فونكتيون_ريكومينداتيونس_باجيناتور": "mypy_boto3_compute_optimizer.paginator.GetLambdaFunctionRecommendationsPaginator",
    "مكتبة_باجيناتور_جلب_لامبدا_فونكتيون_ريكومينداتيونس_باجيناتور_باجينات": "mypy_boto3_compute_optimizer.paginator.GetLambdaFunctionRecommendationsPaginator.paginate",
    "مكتبة_باجيناتور_جلب_ينرولمينت_ستاتوسيس_فور_ورجانيزاتيون_باجيناتور": "mypy_boto3_compute_optimizer.paginator.GetEnrollmentStatusesForOrganizationPaginator",
    "مكتبة_باجيناتور_جلب_ينرولمينت_ستاتوسيس_فور_ورجانيزاتيون_باجيناتور_باجينات": "mypy_boto3_compute_optimizer.paginator.GetEnrollmentStatusesForOrganizationPaginator.paginate",
    "مكتبة_باجيناتور_ديسكريب_ريكومينداتيون_يكسبورت_جوبس_باجيناتور": "mypy_boto3_compute_optimizer.paginator.DescribeRecommendationExportJobsPaginator",
    "مكتبة_باجيناتور_ديسكريب_ريكومينداتيون_يكسبورت_جوبس_باجيناتور_باجينات": "mypy_boto3_compute_optimizer.paginator.DescribeRecommendationExportJobsPaginator.paginate",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_احذف_ريكومينداتيون_بريفيرينسيس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.delete_recommendation_preferences",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_بوت_ريكومينداتيون_بريفيرينسيس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.put_recommendation_preferences",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_اوتو_سكالينج_جمّع_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_auto_scaling_group_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_باجيناتور": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_paginator",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_ردس_داتاباس_ريكومينداتيون_بروجيكتيد_ميتريكس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_rds_database_recommendation_projected_metrics",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_ردس_داتاباس_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_rds_database_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_ريكومينداتيون_بريفيرينسيس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_recommendation_preferences",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_ريكومينداتيون_سوماريس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_recommendation_summaries",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_لامبدا_فونكتيون_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_lambda_function_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_ليسينس_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_license_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_يبس_فولوم_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_ebs_volume_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_يدل_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_idle_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_يفيكتيف_ريكومينداتيون_بريفيرينسيس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_effective_recommendation_preferences",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_يك_2_ريكومينداتيون_بروجيكتيد_ميتريكس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_ec2_recommendation_projected_metrics",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_يك_2_ينستانك_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_ec2_instance_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_يكس_سيرفيك_ريكومينداتيون_بروجيكتيد_ميتريكس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_ecs_service_recommendation_projected_metrics",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_يكس_سيرفيك_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_ecs_service_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_ينرولمينت_ستاتوس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_enrollment_status",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جلب_ينرولمينت_ستاتوسيس_فور_ورجانيزاتيون": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.get_enrollment_statuses_for_organization",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_جينيرات_بريسيجنيد_ورل": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.generate_presigned_url",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_حدّث_ينرولمينت_ستاتوس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.update_enrollment_status",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_ديسكريب_ريكومينداتيون_يكسبورت_جوبس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.describe_recommendation_export_jobs",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_كان_باجينات": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.can_paginate",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_يكسبورت_اوتو_سكالينج_جمّع_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.export_auto_scaling_group_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_يكسبورت_ردس_داتاباس_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.export_rds_database_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_يكسبورت_لامبدا_فونكتيون_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.export_lambda_function_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_يكسبورت_ليسينس_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.export_license_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_يكسبورت_يبس_فولوم_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.export_ebs_volume_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_يكسبورت_يدل_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.export_idle_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_يكسبورت_يك_2_ينستانك_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.export_ec2_instance_recommendations",
    "مكتبة_كلينت_كومبوت_وبتيميزير_كلينت_يكسبورت_يكس_سيرفيك_ريكومينداتيونس": "mypy_boto3_compute_optimizer.client.ComputeOptimizerClient.export_ecs_service_recommendations",
    "مكتبة_كلينت_يكسيبتيونس": "mypy_boto3_compute_optimizer.client.Exceptions",
    "مكتبة_نوع_ديفس_DB_ستوراج_كونفيجوراتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.DBStorageConfigurationTypeDef",
    "مكتبة_نوع_ديفس_EBS_سافينجس_وبورتونيتي_بعد_ديسكاونتس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.EBSSavingsOpportunityAfterDiscountsTypeDef",
    "مكتبة_نوع_ديفس_EBS_سافينجس_يستيماتيون_نمط_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.EBSSavingsEstimationModeTypeDef",
    "مكتبة_نوع_ديفس_EBS_صفّي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.EBSFilterTypeDef",
    "مكتبة_نوع_ديفس_EBS_وتيليزاتيون_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.EBSUtilizationMetricTypeDef",
    "مكتبة_نوع_ديفس_EBS_يستيماتيد_مونثلي_سافينجس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.EBSEstimatedMonthlySavingsTypeDef",
    "مكتبة_نوع_ديفس_EBS_يفيكتيف_ريكومينداتيون_بريفيرينسيس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.EBSEffectiveRecommendationPreferencesTypeDef",
    "مكتبة_نوع_ديفس_ECS_سافينجس_وبورتونيتي_بعد_ديسكاونتس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSSavingsOpportunityAfterDiscountsTypeDef",
    "مكتبة_نوع_ديفس_ECS_سافينجس_يستيماتيون_نمط_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSSavingsEstimationModeTypeDef",
    "مكتبة_نوع_ديفس_ECS_سيرفيك_بروجيكتيد_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSServiceProjectedMetricTypeDef",
    "مكتبة_نوع_ديفس_ECS_سيرفيك_بروجيكتيد_وتيليزاتيون_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSServiceProjectedUtilizationMetricTypeDef",
    "مكتبة_نوع_ديفس_ECS_سيرفيك_ريكومينداتيون_خيار_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSServiceRecommendationOptionTypeDef",
    "مكتبة_نوع_ديفس_ECS_سيرفيك_ريكومينداتيون_صفّي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSServiceRecommendationFilterTypeDef",
    "مكتبة_نوع_ديفس_ECS_سيرفيك_ريكومينداتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSServiceRecommendationTypeDef",
    "مكتبة_نوع_ديفس_ECS_سيرفيك_ريكومينديد_خيار_بروجيكتيد_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSServiceRecommendedOptionProjectedMetricTypeDef",
    "مكتبة_نوع_ديفس_ECS_سيرفيك_وتيليزاتيون_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSServiceUtilizationMetricTypeDef",
    "مكتبة_نوع_ديفس_ECS_يستيماتيد_مونثلي_سافينجس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSEstimatedMonthlySavingsTypeDef",
    "مكتبة_نوع_ديفس_ECS_يفيكتيف_ريكومينداتيون_بريفيرينسيس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ECSEffectiveRecommendationPreferencesTypeDef",
    "مكتبة_نوع_ديفس_RDSDB_ريكومينداتيون_صفّي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSDBRecommendationFilterTypeDef",
    "مكتبة_نوع_ديفس_RDSDB_ريكومينداتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSDBRecommendationTypeDef",
    "مكتبة_نوع_ديفس_RDSDB_ستوراج_ريكومينداتيون_خيار_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSDBStorageRecommendationOptionTypeDef",
    "مكتبة_نوع_ديفس_RDSDB_وتيليزاتيون_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSDBUtilizationMetricTypeDef",
    "مكتبة_نوع_ديفس_RDSDB_ينستانك_ريكومينداتيون_خيار_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSDBInstanceRecommendationOptionTypeDef",
    "مكتبة_نوع_ديفس_RDS_داتاباس_بروجيكتيد_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSDatabaseProjectedMetricTypeDef",
    "مكتبة_نوع_ديفس_RDS_داتاباس_ريكومينديد_خيار_بروجيكتيد_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSDatabaseRecommendedOptionProjectedMetricTypeDef",
    "مكتبة_نوع_ديفس_RDS_سافينجس_يستيماتيون_نمط_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSSavingsEstimationModeTypeDef",
    "مكتبة_نوع_ديفس_RDS_ستوراج_سافينجس_وبورتونيتي_بعد_ديسكاونتس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSStorageSavingsOpportunityAfterDiscountsTypeDef",
    "مكتبة_نوع_ديفس_RDS_ستوراج_يستيماتيد_مونثلي_سافينجس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSStorageEstimatedMonthlySavingsTypeDef",
    "مكتبة_نوع_ديفس_RDS_يفيكتيف_ريكومينداتيون_بريفيرينسيس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSEffectiveRecommendationPreferencesTypeDef",
    "مكتبة_نوع_ديفس_RDS_ينستانك_سافينجس_وبورتونيتي_بعد_ديسكاونتس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSInstanceSavingsOpportunityAfterDiscountsTypeDef",
    "مكتبة_نوع_ديفس_RDS_ينستانك_يستيماتيد_مونثلي_سافينجس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RDSInstanceEstimatedMonthlySavingsTypeDef",
    "مكتبة_نوع_ديفس_S_3_ديستيناتيون_إعداد_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.S3DestinationConfigTypeDef",
    "مكتبة_نوع_ديفس_S_3_ديستيناتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.S3DestinationTypeDef",
    "مكتبة_نوع_ديفس_احذف_ريكومينداتيون_بريفيرينسيس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.DeleteRecommendationPreferencesRequestTypeDef",
    "مكتبة_نوع_ديفس_اكاونت_ينرولمينت_ستاتوس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.AccountEnrollmentStatusTypeDef",
    "مكتبة_نوع_ديفس_اوتو_سكالينج_جمّع_ريكومينداتيون_خيار_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.AutoScalingGroupRecommendationOptionTypeDef",
    "مكتبة_نوع_ديفس_اوتو_سكالينج_جمّع_ريكومينداتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.AutoScalingGroupRecommendationTypeDef",
    "مكتبة_نوع_ديفس_اوتو_سكالينج_جمّع_سافينجس_وبورتونيتي_بعد_ديسكاونتس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.AutoScalingGroupSavingsOpportunityAfterDiscountsTypeDef",
    "مكتبة_نوع_ديفس_اوتو_سكالينج_جمّع_كونفيجوراتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.AutoScalingGroupConfigurationTypeDef",
    "مكتبة_نوع_ديفس_اوتو_سكالينج_جمّع_يستيماتيد_مونثلي_سافينجس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.AutoScalingGroupEstimatedMonthlySavingsTypeDef",
    "مكتبة_نوع_ديفس_باجيناتور_إعداد_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.PaginatorConfigTypeDef",
    "مكتبة_نوع_ديفس_بروجيكتيد_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ProjectedMetricTypeDef",
    "مكتبة_نوع_ديفس_بريفيريد_ريساورك_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.PreferredResourceTypeDef",
    "مكتبة_نوع_ديفس_بوت_ريكومينداتيون_بريفيرينسيس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.PutRecommendationPreferencesRequestTypeDef",
    "مكتبة_نوع_ديفس_تاج_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.TagTypeDef",
    "مكتبة_نوع_ديفس_جبو_معلومات_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GpuInfoTypeDef",
    "مكتبة_نوع_ديفس_جبو_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GpuTypeDef",
    "مكتبة_نوع_ديفس_جلب_EBS_فولوم_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEBSVolumeRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_EBS_فولوم_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEBSVolumeRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ECS_سيرفيك_ريكومينداتيون_بروجيكتيد_ميتريكس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetECSServiceRecommendationProjectedMetricsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ECS_سيرفيك_ريكومينداتيون_بروجيكتيد_ميتريكس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetECSServiceRecommendationProjectedMetricsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ECS_سيرفيك_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetECSServiceRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ECS_سيرفيك_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetECSServiceRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_EC_2_ريكومينداتيون_بروجيكتيد_ميتريكس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEC2RecommendationProjectedMetricsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_EC_2_ريكومينداتيون_بروجيكتيد_ميتريكس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEC2RecommendationProjectedMetricsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_EC_2_ينستانك_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEC2InstanceRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_EC_2_ينستانك_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEC2InstanceRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_RDS_داتاباس_ريكومينداتيون_بروجيكتيد_ميتريكس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRDSDatabaseRecommendationProjectedMetricsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_RDS_داتاباس_ريكومينداتيون_بروجيكتيد_ميتريكس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRDSDatabaseRecommendationProjectedMetricsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_RDS_داتاباس_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRDSDatabaseRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_RDS_داتاباس_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRDSDatabaseRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_اوتو_سكالينج_جمّع_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetAutoScalingGroupRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_اوتو_سكالينج_جمّع_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetAutoScalingGroupRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريكومينداتيون_بريفيرينسيس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRecommendationPreferencesResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريكومينداتيون_بريفيرينسيس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRecommendationPreferencesRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريكومينداتيون_بريفيرينسيس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRecommendationPreferencesRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريكومينداتيون_خطأ_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRecommendationErrorTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريكومينداتيون_سوماريس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRecommendationSummariesResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريكومينداتيون_سوماريس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRecommendationSummariesRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريكومينداتيون_سوماريس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetRecommendationSummariesRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_لامبدا_فونكتيون_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetLambdaFunctionRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_لامبدا_فونكتيون_ريكومينداتيونس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetLambdaFunctionRecommendationsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_جلب_لامبدا_فونكتيون_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetLambdaFunctionRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ليسينس_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetLicenseRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ليسينس_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetLicenseRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_يدل_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetIdleRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_يدل_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetIdleRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_يفيكتيف_ريكومينداتيون_بريفيرينسيس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEffectiveRecommendationPreferencesResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_يفيكتيف_ريكومينداتيون_بريفيرينسيس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEffectiveRecommendationPreferencesRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ينرولمينت_ستاتوس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEnrollmentStatusResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ينرولمينت_ستاتوسيس_فور_ورجانيزاتيون_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEnrollmentStatusesForOrganizationResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ينرولمينت_ستاتوسيس_فور_ورجانيزاتيون_ريكويست_باجينات_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEnrollmentStatusesForOrganizationRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_جلب_ينرولمينت_ستاتوسيس_فور_ورجانيزاتيون_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.GetEnrollmentStatusesForOrganizationRequestTypeDef",
    "مكتبة_نوع_ديفس_جوب_صفّي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.JobFilterTypeDef",
    "مكتبة_نوع_ديفس_حدّث_ينرولمينت_ستاتوس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.UpdateEnrollmentStatusResponseTypeDef",
    "مكتبة_نوع_ديفس_حدّث_ينرولمينت_ستاتوس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.UpdateEnrollmentStatusRequestTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_ريكومينداتيون_يكسبورت_جوبس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.DescribeRecommendationExportJobsResponseTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_ريكومينداتيون_يكسبورت_جوبس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.DescribeRecommendationExportJobsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_ديسكريب_ريكومينداتيون_يكسبورت_جوبس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.DescribeRecommendationExportJobsRequestTypeDef",
    "مكتبة_نوع_ديفس_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ResponseMetadataTypeDef",
    "مكتبة_نوع_ديفس_ريسون_كود_سوماري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ReasonCodeSummaryTypeDef",
    "مكتبة_نوع_ديفس_ريكومينداتيون_بريفيرينسيس_ديتيل_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RecommendationPreferencesDetailTypeDef",
    "مكتبة_نوع_ديفس_ريكومينداتيون_بريفيرينسيس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RecommendationPreferencesTypeDef",
    "مكتبة_نوع_ديفس_ريكومينداتيون_ساورك_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RecommendationSourceTypeDef",
    "مكتبة_نوع_ديفس_ريكومينداتيون_سوماري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RecommendationSummaryTypeDef",
    "مكتبة_نوع_ديفس_ريكومينداتيون_يكسبورت_جوب_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RecommendationExportJobTypeDef",
    "مكتبة_نوع_ديفس_ريكومينديد_خيار_بروجيكتيد_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.RecommendedOptionProjectedMetricTypeDef",
    "مكتبة_نوع_ديفس_سافينجس_وبورتونيتي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.SavingsOpportunityTypeDef",
    "مكتبة_نوع_ديفس_سكوب_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ScopeTypeDef",
    "مكتبة_نوع_ديفس_سوماري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.SummaryTypeDef",
    "مكتبة_نوع_ديفس_سيرفيك_كونفيجوراتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ServiceConfigurationTypeDef",
    "مكتبة_نوع_ديفس_صفّي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.FilterTypeDef",
    "مكتبة_نوع_ديفس_فولوم_ريكومينداتيون_خيار_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.VolumeRecommendationOptionTypeDef",
    "مكتبة_نوع_ديفس_فولوم_ريكومينداتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.VolumeRecommendationTypeDef",
    "مكتبة_نوع_ديفس_فولوم_كونفيجوراتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.VolumeConfigurationTypeDef",
    "مكتبة_نوع_ديفس_كورينت_بيرفورمانك_ريسك_راتينجس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.CurrentPerformanceRiskRatingsTypeDef",
    "مكتبة_نوع_ديفس_كوستوميزابل_متري_باراميتيرس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.CustomizableMetricParametersTypeDef",
    "مكتبة_نوع_ديفس_كونتينير_ريكومينداتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ContainerRecommendationTypeDef",
    "مكتبة_نوع_ديفس_كونتينير_كونفيجوراتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ContainerConfigurationTypeDef",
    "مكتبة_نوع_ديفس_لامبدا_سافينجس_وبورتونيتي_بعد_ديسكاونتس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LambdaSavingsOpportunityAfterDiscountsTypeDef",
    "مكتبة_نوع_ديفس_لامبدا_سافينجس_يستيماتيون_نمط_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LambdaSavingsEstimationModeTypeDef",
    "مكتبة_نوع_ديفس_لامبدا_فونكتيون_ريكومينداتيون_صفّي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LambdaFunctionRecommendationFilterTypeDef",
    "مكتبة_نوع_ديفس_لامبدا_فونكتيون_ريكومينداتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LambdaFunctionRecommendationTypeDef",
    "مكتبة_نوع_ديفس_لامبدا_فونكتيون_ميموري_بروجيكتيد_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LambdaFunctionMemoryProjectedMetricTypeDef",
    "مكتبة_نوع_ديفس_لامبدا_فونكتيون_ميموري_ريكومينداتيون_خيار_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LambdaFunctionMemoryRecommendationOptionTypeDef",
    "مكتبة_نوع_ديفس_لامبدا_فونكتيون_وتيليزاتيون_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LambdaFunctionUtilizationMetricTypeDef",
    "مكتبة_نوع_ديفس_لامبدا_يستيماتيد_مونثلي_سافينجس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LambdaEstimatedMonthlySavingsTypeDef",
    "مكتبة_نوع_ديفس_لامبدا_يفيكتيف_ريكومينداتيون_بريفيرينسيس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LambdaEffectiveRecommendationPreferencesTypeDef",
    "مكتبة_نوع_ديفس_ليسينس_ريكومينداتيون_خيار_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LicenseRecommendationOptionTypeDef",
    "مكتبة_نوع_ديفس_ليسينس_ريكومينداتيون_صفّي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LicenseRecommendationFilterTypeDef",
    "مكتبة_نوع_ديفس_ليسينس_ريكومينداتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LicenseRecommendationTypeDef",
    "مكتبة_نوع_ديفس_ليسينس_كونفيجوراتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.LicenseConfigurationTypeDef",
    "مكتبة_نوع_ديفس_متري_ساورك_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.MetricSourceTypeDef",
    "مكتبة_نوع_ديفس_ميموري_حجم_كونفيجوراتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.MemorySizeConfigurationTypeDef",
    "مكتبة_نوع_ديفس_وتيليزاتيون_بريفيرينك_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.UtilizationPreferenceTypeDef",
    "مكتبة_نوع_ديفس_وتيليزاتيون_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.UtilizationMetricTypeDef",
    "مكتبة_نوع_ديفس_وردير_حسب_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.OrderByTypeDef",
    "مكتبة_نوع_ديفس_يدل_ديمينسيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.IdleDimensionTypeDef",
    "مكتبة_نوع_ديفس_يدل_ريكومينداتيون_خطأ_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.IdleRecommendationErrorTypeDef",
    "مكتبة_نوع_ديفس_يدل_ريكومينداتيون_صفّي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.IdleRecommendationFilterTypeDef",
    "مكتبة_نوع_ديفس_يدل_ريكومينداتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.IdleRecommendationTypeDef",
    "مكتبة_نوع_ديفس_يدل_سافينجس_وبورتونيتي_بعد_ديسكاونتس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.IdleSavingsOpportunityAfterDiscountsTypeDef",
    "مكتبة_نوع_ديفس_يدل_سافينجس_وبورتونيتي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.IdleSavingsOpportunityTypeDef",
    "مكتبة_نوع_ديفس_يدل_سوماري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.IdleSummaryTypeDef",
    "مكتبة_نوع_ديفس_يدل_وتيليزاتيون_متري_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.IdleUtilizationMetricTypeDef",
    "مكتبة_نوع_ديفس_يدل_يستيماتيد_مونثلي_سافينجس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.IdleEstimatedMonthlySavingsTypeDef",
    "مكتبة_نوع_ديفس_يستيماتيد_مونثلي_سافينجس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.EstimatedMonthlySavingsTypeDef",
    "مكتبة_نوع_ديفس_يفيكتيف_بريفيريد_ريساورك_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.EffectivePreferredResourceTypeDef",
    "مكتبة_نوع_ديفس_يفيكتيف_ريكومينداتيون_بريفيرينسيس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.EffectiveRecommendationPreferencesTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_EBS_فولوم_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportEBSVolumeRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_EBS_فولوم_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportEBSVolumeRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_ECS_سيرفيك_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportECSServiceRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_ECS_سيرفيك_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportECSServiceRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_EC_2_ينستانك_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportEC2InstanceRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_EC_2_ينستانك_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportEC2InstanceRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_RDS_داتاباس_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportRDSDatabaseRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_RDS_داتاباس_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportRDSDatabaseRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_اوتو_سكالينج_جمّع_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportAutoScalingGroupRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_اوتو_سكالينج_جمّع_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportAutoScalingGroupRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_ديستيناتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportDestinationTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_لامبدا_فونكتيون_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportLambdaFunctionRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_لامبدا_فونكتيون_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportLambdaFunctionRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_ليسينس_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportLicenseRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_ليسينس_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportLicenseRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_يدل_ريكومينداتيونس_ريسبونس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportIdleRecommendationsResponseTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_يدل_ريكومينداتيونس_ريكويست_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExportIdleRecommendationsRequestTypeDef",
    "مكتبة_نوع_ديفس_يكستيرنال_متري_ستاتوس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExternalMetricStatusTypeDef",
    "مكتبة_نوع_ديفس_يكستيرنال_ميتريكس_بريفيرينك_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.ExternalMetricsPreferenceTypeDef",
    "مكتبة_نوع_ديفس_ينرولمينت_صفّي_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.EnrollmentFilterTypeDef",
    "مكتبة_نوع_ديفس_ينستانك_ريكومينداتيون_خيار_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.InstanceRecommendationOptionTypeDef",
    "مكتبة_نوع_ديفس_ينستانك_ريكومينداتيون_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.InstanceRecommendationTypeDef",
    "مكتبة_نوع_ديفس_ينستانك_سافينجس_وبورتونيتي_بعد_ديسكاونتس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.InstanceSavingsOpportunityAfterDiscountsTypeDef",
    "مكتبة_نوع_ديفس_ينستانك_سافينجس_يستيماتيون_نمط_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.InstanceSavingsEstimationModeTypeDef",
    "مكتبة_نوع_ديفس_ينستانك_يستيماتيد_مونثلي_سافينجس_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.InstanceEstimatedMonthlySavingsTypeDef",
    "مكتبة_نوع_ديفس_ينفيريد_وركلود_سافينج_نوع_ديف": "mypy_boto3_compute_optimizer.type_defs.InferredWorkloadSavingTypeDef",
}

MYPY_BOTO3_COMPUTE_OPTIMIZER_CONSTS = {
    "مكتبة_باجيناتور_TYPE_تشيكينج": "mypy_boto3_compute_optimizer.paginator.TYPE_CHECKING",
}

IMPORT_MODULES = ['mypy_boto3_compute_optimizer', 'mypy_boto3_compute_optimizer.client', 'mypy_boto3_compute_optimizer.paginator', 'mypy_boto3_compute_optimizer.type_defs']
IMPORT_CHECK = r"(?<![\w.])(?:mypy_boto3_compute_optimizer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYPY_BOTO3_COMPUTE_OPTIMIZER_HELP = [
    "# mypy_boto3_compute_optimizer - مكتبة mypy_boto3_compute_optimizer للغة APL",
]

_MYPY_BOTO3_COMPUTE_OPTIMIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mypy_boto3_compute_optimizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYPY_BOTO3_COMPUTE_OPTIMIZER_CONSTS:
        return MYPY_BOTO3_COMPUTE_OPTIMIZER_CONSTS[word]
    if word in MYPY_BOTO3_COMPUTE_OPTIMIZER_FUNCS:
        return MYPY_BOTO3_COMPUTE_OPTIMIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYPY_BOTO3_COMPUTE_OPTIMIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYPY_BOTO3_COMPUTE_OPTIMIZER_TOKEN.sub(_mypy_boto3_compute_optimizer_replace, text)
