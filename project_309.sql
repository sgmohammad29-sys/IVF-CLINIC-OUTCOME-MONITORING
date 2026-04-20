CREATE DATABASE  ivf_project2
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE ivf_project2;

CREATE TABLE ivf_data2 (
  start_time VARCHAR(50),
  end_time VARCHAR(50),
  date_of_first_presentation_for_ivf VARCHAR(50),
  age_in_years INT,
  religion VARCHAR(100),
  tribe VARCHAR(100),
  parity INT,
  is_menses_regular VARCHAR(10),
  menstrual_cycle_length FLOAT,
  number_of_children_alive FLOAT,
  body_mass_index_bmi FLOAT,
  markers_of_ovarian_reserve_done VARCHAR(255),
  antral_follicle_count FLOAT,
  serum_fsh_value_iu_l FLOAT,
  serum_amh_value_pmol_l FLOAT,
  serum_estradiol_value_pmol_l FLOAT,
  primary_cause_of_infertility VARCHAR(255),
  type_of_infertility VARCHAR(50),
  duration_of_infertility_years FLOAT,
  ivf_outcome VARCHAR(50)
) CHARACTER SET utf8mb4;

INSERT INTO ivf_data2 (
  start_time,
  end_time,
  date_of_first_presentation_for_ivf,
  age_in_years,
  religion,
  tribe,
  parity,
  is_menses_regular,
  menstrual_cycle_length,
  number_of_children_alive,
  body_mass_index_bmi,
  markers_of_ovarian_reserve_done,
  antral_follicle_count,
  serum_fsh_value_iu_l,
  serum_amh_value_pmol_l,
  serum_estradiol_value_pmol_l,
  primary_cause_of_infertility,
  type_of_infertility,
  duration_of_infertility_years,
  ivf_outcome
)
VALUES
('2022-01-01','2022-01-02','2022-01-05',32,'Hindu','NA',1,'Yes',28,1,24.3,'AFC, AMH',12,6.4,3.2,180,'PCOS','Primary',4,'Success'),
('2022-01-02','2022-01-03','2022-01-06',35,'Muslim','NA',0,'No',30,0,26.8,'AFC',8,9.1,1.6,150,'Tubal factor','Secondary',6,'Failure'),
('2022-01-03','2022-01-04','2022-01-07',29,'Hindu','NA',0,'Yes',27,0,22.1,'AMH',15,5.2,4.8,210,'Unexplained','Primary',3,'Success'),
('2022-01-04','2022-01-05','2022-01-08',37,'Christian','NA',2,'No',31,2,28.4,'AFC, AMH',6,11.3,0.9,120,'Endometriosis','Secondary',8,'Failure'),
('2022-01-05','2022-01-06','2022-01-09',34,'Hindu','NA',1,'Yes',29,1,25.6,'AFC',10,7.8,2.5,170,'PCOS','Primary',5,'Success'),
('2022-01-06','2022-01-07','2022-01-10',31,'Muslim','NA',0,'Yes',28,0,23.9,'AMH',14,6.1,3.9,200,'Male factor','Primary',2,'Success'),
('2022-01-07','2022-01-08','2022-01-11',36,'Hindu','NA',1,'No',32,1,27.3,'AFC',7,10.5,1.2,140,'Tubal factor','Secondary',7,'Failure'),
('2022-01-08','2022-01-09','2022-01-12',30,'Christian','NA',0,'Yes',27,0,21.8,'AMH',16,4.9,5.1,220,'Unexplained','Primary',2,'Success'),
('2022-01-09','2022-01-10','2022-01-13',38,'Hindu','NA',2,'No',33,2,29.1,'AFC, AMH',5,12.7,0.7,110,'Endometriosis','Secondary',9,'Failure'),
('2022-01-10','2022-01-11','2022-01-14',33,'Muslim','NA',1,'Yes',28,1,24.7,'AFC',11,7.2,2.9,175,'PCOS','Primary',4,'Success'),

('2022-01-11','2022-01-12','2022-01-15',34,'Hindu','NA',1,'Yes',28,1,24.5,'AFC',12,6.9,3.1,182,'PCOS','Primary',4,'Success'),
('2022-01-12','2022-01-13','2022-01-16',36,'Muslim','NA',0,'No',30,0,26.2,'AFC',9,8.8,1.9,155,'Tubal factor','Secondary',6,'Failure'),
('2022-01-13','2022-01-14','2022-01-17',28,'Hindu','NA',0,'Yes',27,0,21.5,'AMH',16,4.6,5.3,225,'Unexplained','Primary',2,'Success'),
('2022-01-14','2022-01-15','2022-01-18',39,'Christian','NA',2,'No',33,2,29.6,'AFC, AMH',4,13.2,0.6,105,'Endometriosis','Secondary',10,'Failure'),
('2022-01-15','2022-01-16','2022-01-19',31,'Hindu','NA',0,'Yes',28,0,23.4,'AMH',14,5.9,4.1,205,'Male factor','Primary',3,'Success'),
('2022-01-16','2022-01-17','2022-01-20',35,'Muslim','NA',1,'No',31,1,27.0,'AFC',8,9.7,1.5,145,'Tubal factor','Secondary',7,'Failure'),
('2022-01-17','2022-01-18','2022-01-21',29,'Hindu','NA',0,'Yes',27,0,22.3,'AMH',15,5.1,4.7,215,'Unexplained','Primary',3,'Success'),
('2022-01-18','2022-01-19','2022-01-22',37,'Christian','NA',2,'No',32,2,28.7,'AFC, AMH',6,11.6,0.8,125,'Endometriosis','Secondary',8,'Failure'),
('2022-01-19','2022-01-20','2022-01-23',33,'Hindu','NA',1,'Yes',29,1,25.1,'AFC',11,7.5,2.7,168,'PCOS','Primary',5,'Success'),
('2022-01-20','2022-01-21','2022-01-24',30,'Muslim','NA',0,'Yes',28,0,23.0,'AMH',15,5.4,4.4,210,'Male factor','Primary',2,'Success'),

('2022-01-21','2022-01-22','2022-01-25',38,'Hindu','NA',2,'No',33,2,29.3,'AFC, AMH',5,12.4,0.9,115,'Endometriosis','Secondary',9,'Failure'),
('2022-01-22','2022-01-23','2022-01-26',34,'Christian','NA',1,'Yes',29,1,24.9,'AFC',12,6.8,3.0,178,'PCOS','Primary',4,'Success'),
('2022-01-23','2022-01-24','2022-01-27',31,'Hindu','NA',0,'Yes',28,0,23.6,'AMH',14,5.8,4.0,202,'Unexplained','Primary',3,'Success'),
('2022-01-24','2022-01-25','2022-01-28',36,'Muslim','NA',1,'No',31,1,27.5,'AFC',7,10.9,1.1,138,'Tubal factor','Secondary',7,'Failure'),
('2022-01-25','2022-01-26','2022-01-29',29,'Hindu','NA',0,'Yes',27,0,22.0,'AMH',16,4.7,5.0,218,'Unexplained','Primary',2,'Success'),
('2022-01-26','2022-01-27','2022-01-30',37,'Christian','NA',2,'No',32,2,28.9,'AFC, AMH',6,11.8,0.8,123,'Endometriosis','Secondary',8,'Failure'),
('2022-01-27','2022-01-28','2022-01-31',33,'Hindu','NA',1,'Yes',29,1,25.3,'AFC',11,7.6,2.6,172,'PCOS','Primary',5,'Success'),
('2022-01-28','2022-01-29','2022-02-01',30,'Muslim','NA',0,'Yes',28,0,23.2,'AMH',15,5.3,4.5,212,'Male factor','Primary',2,'Success'),
('2022-01-29','2022-01-30','2022-02-02',39,'Hindu','NA',2,'No',33,2,29.8,'AFC, AMH',4,13.5,0.6,108,'Endometriosis','Secondary',10,'Failure'),
('2022-01-30','2022-01-31','2022-02-03',34,'Christian','NA',1,'Yes',29,1,24.8,'AFC',12,6.7,3.2,180,'PCOS','Primary',4,'Success');



SELECT COUNT(*) FROM ivf_data2;
SELECT * FROM ivf_data2 LIMIT 10;












CREATE TABLE ivf_data2_statistics (
column_name VARCHAR(100), mean_val FLOAT, median_val FLOAT, mode_val FLOAT,
std_dev FLOAT, variance FLOAT, range_val FLOAT, skewness FLOAT, kurtosis FLOAT);

INSERT INTO ivf_data2_statistics VALUES
('age_in_years',33.6000,34.0000,34.0000,3.2208,10.3733,11.0000,-0.0154,-1.1518),
('parity',0.8333,1.0000,0.0000,0.7782,0.6056,2.0000,0.3146,-1.3090),
('menstrual_cycle_length',29.5000,29.0000,28.0000,2.0453,4.1833,6.0000,0.5048,-1.1428),
('number_of_children_alive',0.8333,1.0000,0.0000,0.7782,0.6056,2.0000,0.3146,-1.3090),
('body_mass_index_bmi',25.4867,25.0000,21.5000,2.5467,6.4858,8.3000,0.1966,-1.1781),
('antral_follicle_count',10.5333,11.0000,12.0000,3.9305,15.4489,12.0000,-0.1828,-1.3594),
('serum_fsh_value_iu_l',8.1800,7.3500,4.6000,2.8206,7.9556,8.9000,0.5097,-1.1528),
('serum_amh_value_pmol_l',2.7200,2.8000,0.6000,1.5587,2.4296,4.7000,0.1044,-1.4132),
('serum_estradiol_value_pmol_l',168.5333,173.5000,180.0000,37.8354,1431.5156,120.0000,-0.2015,-1.2773),
('duration_of_infertility_years',5.1333,4.5000,2.0000,2.5656,6.5822,8.0000,0.4303,-1.0697);